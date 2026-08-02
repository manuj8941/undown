"""
Main Window for Universal Downloader Application.
Refined modern UI implementation with responsive layout and smooth control states.
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QFrame, QMainWindow, QScrollArea, QVBoxLayout, QWidget

from universal_downloader.ui.components.info_section import InfoSection
from universal_downloader.ui.components.output_section import OutputSection
from universal_downloader.ui.components.quality_section import QualitySection
from universal_downloader.ui.components.status_section import StatusSection
from universal_downloader.ui.components.url_section import URLSection
from universal_downloader.ui.styles import DARK_THEME_QSS
from universal_downloader.workers import AnalysisWorker, DownloadWorker


class MainWindow(QMainWindow):
    """Main Application Window for Universal Downloader."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Universal Downloader")
        self.resize(1000, 700)
        self.setMinimumSize(880, 620)

        # Apply modern dark theme stylesheet
        self.setStyleSheet(DARK_THEME_QSS)

        self.analysis_worker = None
        self.download_worker = None
        self.selected_format = None
        self.is_downloading = False

        self._init_ui()
        self._wire_signals()

    def _init_ui(self):
        # Central Scrollable Widget container for responsive window resizing
        scroll_area = QScrollArea(self)
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.setCentralWidget(scroll_area)

        container_widget = QWidget()
        scroll_area.setWidget(container_widget)

        main_layout = QVBoxLayout(container_widget)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(14)

        # 1. URL Input & Analyze Section
        self.url_section = URLSection()

        # 2. Media Information & Thumbnail Section
        self.info_section = InfoSection()

        # 3. Format / Quality Selection Section
        self.quality_section = QualitySection()

        # 4. Output Path & Download Action Section
        self.output_section = OutputSection()

        # 5. Progress & Status Section
        self.status_section = StatusSection()

        # Assemble layout vertically
        main_layout.addWidget(self.url_section)
        main_layout.addWidget(self.info_section)
        main_layout.addWidget(self.quality_section)
        main_layout.addWidget(self.output_section)
        main_layout.addWidget(self.status_section)
        main_layout.addStretch()

        # Convenient accessors to required elements
        self.url_input = self.url_section.url_input
        self.analyze_button = self.url_section.analyze_button
        self.thumbnail_placeholder = self.info_section.thumbnail_placeholder_label
        self.video_info_placeholder = self.info_section.info_placeholder_label
        self.quality_combo = self.quality_section.quality_combo
        self.output_input = self.output_section.output_input
        self.browse_button = self.output_section.browse_button
        self.download_button = self.output_section.download_button
        self.progress_bar = self.status_section.progress_bar
        self.status_label = self.status_section.status_label

    def _wire_signals(self):
        """Wire UI events to controller actions."""
        self.analyze_button.clicked.connect(self.start_analysis)
        self.url_input.returnPressed.connect(self.start_analysis)

        # Format selection signals
        self.quality_section.format_selected.connect(self._on_format_selected)
        self.quality_section.format_cleared.connect(self._on_format_cleared)

        # Download / Cancel button action handler
        self.download_button.clicked.connect(self._on_download_button_clicked)

    def start_analysis(self):
        """Trigger background yt-dlp metadata extraction with loading indicators."""
        if self.is_downloading:
            return

        url = self.url_input.text().strip()

        if not url:
            self.status_section.set_status("Please enter a valid URL.", color="#EF4444")
            self.download_button.setEnabled(False)
            return

        # Prepare UI for analysis
        self.url_section.set_loading(True)
        self.download_button.setEnabled(False)
        self.selected_format = None
        self.status_section.set_status("Analyzing URL metadata...")
        self.status_section.reset_progress()
        self.info_section.show_loading()
        self.quality_section.reset_display()

        # Stop existing worker if running
        if self.analysis_worker and self.analysis_worker.isRunning():
            self.analysis_worker.terminate()
            self.analysis_worker.wait()

        # Launch background AnalysisWorker
        self.analysis_worker = AnalysisWorker(url, self)
        self.analysis_worker.analysis_finished.connect(self._on_analysis_success)
        self.analysis_worker.analysis_error.connect(self._on_analysis_failed)
        self.analysis_worker.start()

    def _on_analysis_success(self, metadata: dict, thumb_bytes: bytes):
        """Handle successful metadata extraction."""
        self.url_section.set_loading(False)

        pixmap = QPixmap()
        if thumb_bytes:
            image = QImage()
            if image.loadFromData(thumb_bytes):
                pixmap = QPixmap.fromImage(image)

        # Update metadata display
        self.info_section.display_metadata(metadata, pixmap)

        # Populate available Video and Audio formats
        video_formats = metadata.get("video_formats", [])
        audio_formats = metadata.get("audio_formats", [])
        self.quality_section.populate_formats(video_formats, audio_formats)

        # Keep Download button disabled until a format is selected
        self.download_button.setEnabled(False)
        self.status_section.set_status("Analysis complete. Select a format to download.")

    def _on_analysis_failed(self, error_message: str):
        """Handle metadata extraction failure gracefully."""
        self.url_section.set_loading(False)

        # Keep download button disabled on failure
        self.download_button.setEnabled(False)
        self.selected_format = None
        self.quality_section.reset_display()

        # Show friendly error message in info frame
        self.info_section.show_error(error_message)
        self.status_section.set_status("Analysis failed.", color="#EF4444")

    def _on_format_selected(self, format_dict: dict):
        """Enable Download button when a valid format is selected."""
        self.selected_format = format_dict
        if not self.is_downloading:
            self.download_button.setEnabled(True)
            container = format_dict.get("container", "").upper()
            self.status_section.set_status(f"Format selected ({container}). Ready to download.")

    def _on_format_cleared(self):
        """Disable Download button when no format is selected."""
        self.selected_format = None
        if not self.is_downloading:
            self.download_button.setEnabled(False)

    def _on_download_button_clicked(self):
        """Dispatch action to Start or Cancel download depending on active state."""
        if self.is_downloading:
            self.cancel_download()
        else:
            self.start_download()

    def start_download(self):
        """Trigger background media download."""
        if not self.selected_format:
            self.status_section.set_status("Please select a format first.", color="#EF4444")
            return

        url = self.url_input.text().strip()
        output_dir = self.output_input.text().strip()

        if not output_dir:
            self.status_section.set_status("Please select a valid output folder.", color="#EF4444")
            return

        # Set downloading state & lock UI controls
        self.is_downloading = True
        self.analyze_button.setEnabled(False)
        self.url_input.setEnabled(False)
        self.output_input.setEnabled(False)
        self.browse_button.setEnabled(False)
        self.quality_combo.setEnabled(False)

        # Update button text to Cancel Download
        self.output_section.set_downloading_state(True)
        self.download_button.setEnabled(True)

        self.status_section.set_status("Starting download...")
        self.status_section.progress_bar.setValue(0)

        # Launch background DownloadWorker
        self.download_worker = DownloadWorker(url, self.selected_format, output_dir, self)
        self.download_worker.download_progress.connect(self._on_download_progress)
        self.download_worker.download_finished.connect(self._on_download_finished)
        self.download_worker.download_cancelled.connect(self._on_download_cancelled)
        self.download_worker.download_error.connect(self._on_download_error)
        self.download_worker.start()

    def cancel_download(self):
        """Request cancellation of active download."""
        if self.download_worker and self.download_worker.isRunning():
            self.status_section.set_status("Cancelling download...", color="#F59E0B")
            self.download_button.setEnabled(False)
            self.download_worker.cancel()

    def _on_download_progress(self, pdata: dict):
        """Update progress bar percentage, speed, ETA, and status message."""
        percent = pdata.get("percent", 0.0)
        speed_str = pdata.get("speed_str", "N/A")
        eta_str = pdata.get("eta_str", "N/A")
        status_msg = pdata.get("status_msg", "")

        self.status_section.update_progress(percent, speed_str, eta_str, status_msg=status_msg)

    def _on_download_finished(self, output_dir: str):
        """Handle successful download completion."""
        self._unlock_ui()
        self.status_section.progress_bar.setValue(100)
        self.status_section.set_status("Completed! File saved successfully.", color="#10B981")

    def _on_download_cancelled(self):
        """Handle download cancellation and return to Ready state."""
        self._unlock_ui()
        self.status_section.reset_progress()
        self.status_section.set_status("Ready", color="#38BDF8")

    def _on_download_error(self, error_message: str):
        """Handle download failure gracefully."""
        self._unlock_ui()
        self.status_section.set_status(f"Download Error: {error_message}", color="#EF4444")

    def _unlock_ui(self):
        """Reset download state and re-enable UI controls."""
        self.is_downloading = False
        self.output_section.set_downloading_state(False)
        self.download_button.setEnabled(self.selected_format is not None)

        self.analyze_button.setEnabled(True)
        self.url_input.setEnabled(True)
        self.output_input.setEnabled(True)
        self.browse_button.setEnabled(True)
        self.quality_combo.setEnabled(True)
