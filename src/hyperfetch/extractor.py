"""
yt-dlp Metadata Extractor Module.
Provides helper functions to extract media info, parse video/audio formats,
and auto-download portable binaries (ffmpeg, quickjs).
Automatically cycles through YouTube player clients (web, mweb, android, ios, tv, web_embedded)
in the background to bypass rate limits silently.
"""

import os
import sys
import shutil
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional
import yt_dlp


def get_bundle_bin_dir() -> Path:
    """Return package bin directory, checking sys._MEIPASS first when frozen in PyInstaller."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        meipass_bin = Path(sys._MEIPASS) / "hyperfetch" / "bin"
        if meipass_bin.exists():
            return meipass_bin

    package_bin = (Path(__file__).parent / "bin").resolve()
    package_bin.mkdir(parents=True, exist_ok=True)
    return package_bin


def ensure_binaries():
    """Ensure ffmpeg.exe and quickjs.exe exist in package bin directory."""
    package_bin = get_bundle_bin_dir()

    # 1. Ensure ffmpeg.exe
    ffmpeg_target = package_bin / "ffmpeg.exe"
    if not ffmpeg_target.exists():
        try:
            import imageio_ffmpeg
            src_exe = imageio_ffmpeg.get_ffmpeg_exe()
            if src_exe and os.path.exists(src_exe):
                shutil.copy2(src_exe, ffmpeg_target)
        except Exception as e:
            print(f"Notice: Could not setup ffmpeg.exe: {e}")

    # 2. Ensure quickjs.exe
    quickjs_target = package_bin / "quickjs.exe"
    if not quickjs_target.exists():
        try:
            qjs_url = "https://github.com/quickjs-ng/quickjs/releases/download/v0.16.0/qjs-windows-x86_64.exe"
            req = urllib.request.Request(qjs_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                content = resp.read()
                with open(quickjs_target, "wb") as f:
                    f.write(content)
        except Exception as e:
            print(f"Notice: Could not auto-download quickjs.exe: {e}")


ensure_binaries()


def get_common_ydl_opts(client_name: Optional[str] = None) -> Dict[str, Any]:
    """
    Return shared yt-dlp configuration dictionary.
    Optionally accepts a specific YouTube player_client override.
    """
    class QuietLogger:
        def debug(self, msg): pass
        def warning(self, msg): pass
        def error(self, msg): pass

    opts = {
        "no_color": True,
        "quiet": True,
        "no_warnings": True,
        "nocheckcertificate": True,
        "http_headers": {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
            ),
        },
        "logger": QuietLogger(),
    }

    if client_name:
        opts["extractor_args"] = {
            "youtube": {
                "player_client": [client_name],
            }
        }

    package_bin = get_bundle_bin_dir()

    # Register QuickJS if available
    qjs_target = package_bin / "quickjs.exe"
    qjs_bin = str(qjs_target) if qjs_target.exists() else shutil.which("quickjs")
    if qjs_bin:
        opts["js_runtimes"] = {"quickjs": {"path": qjs_bin}}

    # Register FFmpeg location
    ffmpeg_target = package_bin / "ffmpeg.exe"
    ffmpeg_bin = str(ffmpeg_target) if ffmpeg_target.exists() else shutil.which("ffmpeg")
    if ffmpeg_bin:
        opts["ffmpeg_location"] = str(Path(ffmpeg_bin).parent)

    return opts


def format_duration(seconds: Optional[int]) -> str:
    """Format duration seconds into HH:MM:SS or MM:SS format."""
    if seconds is None:
        return "Unknown"
    try:
        sec = int(seconds)
        hours = sec // 3600
        minutes = (sec % 3600) // 60
        secs = sec % 60
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        return f"{minutes:02d}:{secs:02d}"
    except (ValueError, TypeError):
        return "Unknown"


def format_filesize(num_bytes: Optional[int]) -> str:
    """Format byte size into human readable string (KB, MB, GB)."""
    if not num_bytes or num_bytes <= 0:
        return "Unknown size"
    try:
        size = float(num_bytes)
        for unit in ["B", "KB", "MB", "GB"]:
            if abs(size) < 1024.0:
                return f"~{size:.1f} {unit}"
            size /= 1024.0
        return f"~{size:.1f} TB"
    except (ValueError, TypeError):
        return "Unknown size"


def parse_formats(raw_formats: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """
    Categorize raw yt-dlp formats into Video and Audio lists with clean labels.
    """
    video_formats = []
    audio_formats = []
    seen_video_keys = set()
    seen_audio_keys = set()

    for fmt in raw_formats:
        fmt_id = fmt.get("format_id")
        ext = fmt.get("ext") or "mp4"
        vcodec = fmt.get("vcodec") or "none"
        acodec = fmt.get("acodec") or "none"
        height = fmt.get("height")
        width = fmt.get("width")
        filesize = fmt.get("filesize") or fmt.get("filesize_approx")
        size_str = format_filesize(filesize)

        # 1. Video Formats (has video stream)
        if vcodec != "none":
            res_str = f"{height}p" if height else (fmt.get("format_note") or "Video")
            if width and height:
                res_detail = f"{res_str} ({width}x{height})"
            else:
                res_detail = res_str

            key = (res_str, ext)
            if key not in seen_video_keys:
                seen_video_keys.add(key)
                label = f"[Video] {res_detail} | Container: {ext.upper()} | Size: {size_str}"
                video_formats.append({
                    "type": "video",
                    "format_id": fmt_id,
                    "resolution": res_str,
                    "container": ext.lower(),
                    "filesize": filesize,
                    "filesize_str": size_str,
                    "needs_audio_merge": (acodec == "none"),
                    "label": label,
                    "raw": fmt,
                })

        # 2. Audio Formats (audio only)
        elif acodec != "none":
            abr = fmt.get("abr") or fmt.get("tbr")
            bitrate_str = f"{int(abr)} kbps" if abr else "Audio"
            clean_codec = acodec.split(".")[0] if isinstance(acodec, str) else "audio"

            key = (clean_codec, bitrate_str, ext)
            if key not in seen_audio_keys:
                seen_audio_keys.add(key)
                label = f"[Audio] {clean_codec.upper()} @ {bitrate_str} | Container: {ext.upper()} | Size: {size_str}"
                audio_formats.append({
                    "type": "audio",
                    "format_id": fmt_id,
                    "codec": clean_codec,
                    "bitrate": bitrate_str,
                    "container": ext.lower(),
                    "filesize": filesize,
                    "filesize_str": size_str,
                    "label": label,
                    "raw": fmt,
                })

    # Sort video formats by height descending
    video_formats.sort(
        key=lambda x: x["raw"].get("height") or 0,
        reverse=True
    )

    # Sort audio formats by bitrate descending
    audio_formats.sort(
        key=lambda x: x["raw"].get("abr") or x["raw"].get("tbr") or 0,
        reverse=True
    )

    return {
        "video": video_formats,
        "audio": audio_formats,
    }


def extract_media_info(url: str) -> Dict[str, Any]:
    """
    Extract metadata and formats from a media URL using yt-dlp without downloading content.
    Automatically cycles through YouTube player clients (web, mweb, android, ios, tv, web_embedded)
    silently in the background if a bot challenge or rate restriction occurs.
    """
    clean_url = url.strip()
    if not clean_url.startswith(("http://", "https://")):
        raise ValueError("Invalid URL: must start with http:// or https://")

    # Sequence of YouTube player clients to attempt silently
    clients_sequence = [None, "web", "mweb", "android", "ios", "tv", "web_embedded", "tv_embedded"]
    info = None
    last_exception = None

    for client in clients_sequence:
        ydl_opts = get_common_ydl_opts(client_name=client)
        ydl_opts["skip_download"] = True
        ydl_opts["extract_flat"] = False

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(clean_url, download=False)
                if info:
                    break
        except Exception as e:
            last_exception = e
            err_str = str(e)
            # If error is not a bot challenge or video unavailable, raise immediately
            if not ("Sign in to confirm" in err_str or "bot" in err_str.lower() or "unavailable" in err_str.lower()):
                raise e

    if info is None:
        raise ValueError(
            "YouTube is temporarily restricting access to this link. Please try again in a few moments."
        )

    # If URL points to a playlist, use first entry
    if "entries" in info and info["entries"]:
        first_entry = next((e for e in info["entries"] if e), None)
        if first_entry:
            info = first_entry

    title = info.get("title") or "Unknown Title"
    uploader = (
        info.get("uploader")
        or info.get("channel")
        or info.get("uploader_id")
        or "Unknown Uploader"
    )
    duration_sec = info.get("duration")
    duration_str = format_duration(duration_sec)

    # Thumbnail URL
    thumbnail_url = info.get("thumbnail")
    if not thumbnail_url and info.get("thumbnails"):
        thumbnail_url = info["thumbnails"][-1].get("url")

    # Formats
    raw_formats = info.get("formats", [])
    parsed_formats = parse_formats(raw_formats)

    return {
        "title": title,
        "uploader": uploader,
        "duration": duration_str,
        "raw_duration": duration_sec,
        "thumbnail_url": thumbnail_url,
        "webpage_url": info.get("webpage_url") or clean_url,
        "extractor": info.get("extractor_key") or info.get("extractor") or "Generic",
        "video_formats": parsed_formats["video"],
        "audio_formats": parsed_formats["audio"],
    }


def fetch_thumbnail_bytes(url: str, timeout: int = 10) -> Optional[bytes]:
    """Fetch image raw bytes from a thumbnail URL."""
    if not url:
        return None
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        )
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.read()
    except Exception as e:
        print(f"Warning: Failed to download thumbnail image from {url}: {e}")
        return None
