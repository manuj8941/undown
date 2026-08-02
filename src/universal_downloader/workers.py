"""
Background Worker Threads for Universal Downloader.
Ensures non-blocking GUI operations, cancellation handling, FFmpeg integration,
and real-time progress updates.
"""

import os
import re
import shutil
from pathlib import Path
from typing import Any, Dict
from PySide6.QtCore import QThread, Signal
import yt_dlp
from universal_downloader import extractor


class DownloadCancelledException(Exception):
    """Custom exception raised when download is cancelled by user."""
    pass


def _setup_bin_path():
    """Ensure bundled bin directory containing quickjs.exe is registered in PATH."""
    bin_dir = str((Path(__file__).parent / "bin").resolve())
    if bin_dir not in os.environ.get("PATH", ""):
        os.environ["PATH"] = bin_dir + os.pathsep + os.environ.get("PATH", "")


_setup_bin_path()


def clean_error_text(raw_error: str) -> str:
    """Strip ANSI escape sequences, control characters, and ERROR prefixes from text."""
    if not raw_error:
        return "Unknown error"
    cleaned = re.sub(r"\x1b\[[0-9;]*[a-zA-Z]", "", raw_error)
    cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", cleaned)
    cleaned = cleaned.replace("ERROR: ", "").strip()
    return cleaned.split("\n")[0]


class AnalysisWorker(QThread):
    """
    Background worker thread to extract metadata using yt-dlp
    and download thumbnail image bytes asynchronously.
    """

    # Signals
    analysis_finished = Signal(dict, bytes)  # (metadata_dict, thumbnail_bytes)
    analysis_error = Signal(str)             # (error_message)

    def __init__(self, url: str, parent=None):
        super().__init__(parent)
        self.url = url.strip()

    def run(self):
        """Execute extraction in background thread."""
        if not self.url:
            self.analysis_error.emit("Please enter a valid URL.")
            return

        try:
            # 1. Extract metadata via yt-dlp
            metadata = extractor.extract_media_info(self.url)

            # 2. Fetch thumbnail bytes if thumbnail URL is available
            thumb_bytes = b""
            thumb_url = metadata.get("thumbnail_url")
            if thumb_url:
                fetched = extractor.fetch_thumbnail_bytes(thumb_url)
                if fetched:
                    thumb_bytes = fetched

            self.analysis_finished.emit(metadata, thumb_bytes)

        except Exception as e:
            err_msg = str(e)
            if "Sign in to confirm" in err_msg or "bot" in err_msg.lower() or "restricting access" in err_msg.lower():
                user_friendly = "YouTube is temporarily restricting access to this link. Please try again in a few moments."
            elif "Unsupported URL" in err_msg or "is not a valid URL" in err_msg:
                user_friendly = "Unsupported or invalid URL format."
            elif "HTTP Error 404" in err_msg or "Video unavailable" in err_msg:
                user_friendly = "Video is unavailable or has been removed."
            elif "Private video" in err_msg:
                user_friendly = "This video is private."
            else:
                user_friendly = f"Failed to extract info: {clean_error_text(err_msg)}"

            self.analysis_error.emit(user_friendly)




class DownloadWorker(QThread):
    """
    Background worker thread to execute media downloading using yt-dlp.
    Supports cancellation, partial file cleanup, FFmpeg stream merging, and real-time UI signals.
    """

    # Signals
    download_progress = Signal(dict)   # {"percent": float, "speed_str": str, "eta_str": str, "status_msg": str}
    download_finished = Signal(str, str) # (output_dir, actual_file_path)
    download_cancelled = Signal()      # Emitted on user cancellation
    download_error = Signal(str)       # error_message

    def __init__(self, url: str, format_data: Dict[str, Any], output_dir: str, parent=None):
        super().__init__(parent)
        self.url = url.strip()
        self.format_data = format_data
        self.output_dir = output_dir.strip()
        self._is_cancelled = False
        self._downloaded_file_path = ""

    def cancel(self):
        """Signal worker to cancel current download safely."""
        self._is_cancelled = True

    def _progress_hook(self, d: Dict[str, Any]):
        """Callback invoked by yt-dlp during download progress."""
        if self._is_cancelled:
            raise DownloadCancelledException("Download cancelled by user.")

        status = d.get("status")
        fn = d.get("filename") or d.get("filepath")
        if fn and not fn.endswith((".part", ".ytdl", ".temp")):
            self._downloaded_file_path = fn

        if status == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
            downloaded = d.get("downloaded_bytes", 0)
            percent = (downloaded / total * 100.0) if total > 0 else 0.0

            speed_bytes = d.get("speed")
            if speed_bytes:
                speed_str = extractor.format_filesize(speed_bytes) + "/s"
            else:
                raw_speed = d.get("_speed_str", "N/A")
                speed_str = clean_error_text(raw_speed)

            eta_sec = d.get("eta")
            if eta_sec is not None:
                eta_str = extractor.format_duration(eta_sec)
            else:
                raw_eta = d.get("_eta_str", "N/A")
                eta_str = clean_error_text(raw_eta)

            self.download_progress.emit({
                "percent": percent,
                "speed_str": speed_str,
                "eta_str": eta_str,
                "status": "downloading",
                "status_msg": f"Downloading... {percent:.1f}% ({speed_str}, ETA: {eta_str})"
            })

        elif status == "finished":
            self.download_progress.emit({
                "percent": 99.0,
                "speed_str": "Finishing",
                "eta_str": "00:00",
                "status": "finished",
                "status_msg": "Download complete. Processing media..."
            })

    def _postprocessor_hook(self, d: Dict[str, Any]):
        """Callback invoked by yt-dlp during FFmpeg postprocessing/merging."""
        if self._is_cancelled:
            raise DownloadCancelledException("Download cancelled by user.")

        status = d.get("status")
        fn = d.get("filepath") or d.get("filename")
        if fn and not fn.endswith((".part", ".ytdl", ".temp")):
            self._downloaded_file_path = fn

        if status == "started":
            self.download_progress.emit({
                "percent": 99.0,
                "speed_str": "FFmpeg",
                "eta_str": "00:00",
                "status": "merging",
                "status_msg": "Merging video & audio with FFmpeg..."
            })

    def _cleanup_partial_files(self):
        """Remove temporary partial download files (.part, .ytdl, etc.)."""
        if not os.path.exists(self.output_dir):
            return

        try:
            for item in os.listdir(self.output_dir):
                if item.endswith((".part", ".ytdl", ".temp")) or ".f" in item:
                    file_path = os.path.join(self.output_dir, item)
                    if os.path.isfile(file_path):
                        try:
                            os.remove(file_path)
                            print(f"Cleaned partial file: {file_path}")
                        except Exception as e:
                            print(f"Warning: Could not remove partial file {file_path}: {e}")
        except Exception as e:
            print(f"Warning: Partial cleanup failed: {e}")

    def run(self):
        """Execute download operation in background thread."""
        if not os.path.exists(self.output_dir):
            try:
                os.makedirs(self.output_dir, exist_ok=True)
            except Exception as e:
                self.download_error.emit(f"Output directory invalid: {e}")
                return

        format_id = self.format_data.get("format_id")
        fmt_type = self.format_data.get("type", "video")
        needs_audio = self.format_data.get("needs_audio_merge", True)

        # Select format specification with bestaudio fallback for DASH video streams
        if fmt_type == "video" and needs_audio and format_id:
            format_spec = f"{format_id}+bestaudio/bestaudio*/best"
        elif format_id:
            format_spec = format_id
        else:
            format_spec = "best"

        # Use common configuration dictionary
        ydl_opts = extractor.get_common_ydl_opts()
        ydl_opts["format"] = format_spec
        ydl_opts["outtmpl"] = os.path.join(self.output_dir, "%(title)s.%(ext)s")
        ydl_opts["progress_hooks"] = [self._progress_hook]
        ydl_opts["postprocessor_hooks"] = [self._postprocessor_hook]

        # Check FFmpeg availability if video-only stream needs audio merging
        ffmpeg_loc = ydl_opts.get("ffmpeg_location")
        if fmt_type == "video" and needs_audio and not ffmpeg_loc:
            self.download_error.emit("FFmpeg is missing. FFmpeg is required to merge high quality video and audio streams.")
            return

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info_dict = ydl.extract_info(self.url, download=True)
                if info_dict and not self._downloaded_file_path:
                    try:
                        self._downloaded_file_path = ydl.prepare_filename(info_dict)
                    except Exception:
                        pass

            if self._is_cancelled:
                self._cleanup_partial_files()
                self.download_cancelled.emit()
            else:
                self.download_finished.emit(self.output_dir, self._downloaded_file_path)

        except DownloadCancelledException:
            self._cleanup_partial_files()
            self.download_cancelled.emit()


        except Exception as e:
            if self._is_cancelled:
                self._cleanup_partial_files()
                self.download_cancelled.emit()
            else:
                cleaned_msg = clean_error_text(str(e))
                self.download_error.emit(cleaned_msg)
