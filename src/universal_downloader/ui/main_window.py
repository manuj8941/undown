"""
Main Window for Universal Downloader Application.
Implements modern Light/Dark Theme toggle and About/Developer Contact dialog.
"""

import os
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices, QImage, QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenu,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from universal_downloader import config_manager
from universal_downloader.ui.components.about_dialog import AboutDialog
from universal_downloader.ui.components.info_section import InfoSection
from universal_downloader.ui.components.output_section import OutputSection
from universal_downloader.ui.components.quality_section import QualitySection
from universal_downloader.ui.components.status_section import StatusSection
from universal_downloader.ui.components.url_section import URLSection
from universal_downloader.ui.styles import DARK_THEME_QSS, LIGHT_THEME_QSS
from universal_downloader.workers import AnalysisWorker, DownloadWorker


class MainWindow(QMainWindow):
    """Main Application Window for Universal Downloader."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Universal Downloader")
        self.resize(1180, 780)
        self.setMinimumSize(1020, 680)

        self.is_dark_theme = False
        self.setStyleSheet(LIGHT_THEME_QSS)

        self.analysis_worker = None
        self.download_worker = None
        self.selected_format = None
        self.is_downloading = False

        self._init_ui()
        self._wire_signals()

    def _init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        root_layout = QHBoxLayout(main_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # ==========================================
        # 1. LEFT NAVIGATION SIDEBAR
        # ==========================================
        sidebar = QFrame()
        sidebar.setObjectName("SidebarFrame")
        sidebar.setFixedWidth(230)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 24, 20, 24)
        sidebar_layout.setSpacing(16)

        # App Logo & Title
        logo_layout = QHBoxLayout()
        logo_layout.setSpacing(10)

        app_logo = QLabel("📥")
        app_logo.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #F43F5E, stop:1 #8B5CF6); "
            "color: #FFFFFF; font-size: 16px; font-weight: 800; border-radius: 8px; padding: 6px;"
        )

        app_title = QLabel("Universal\nDownloader")
        app_title.setObjectName("AppLogoTitle")

        logo_layout.addWidget(app_logo)
        logo_layout.addWidget(app_title, stretch=1)

        # Sidebar Navigation Tabs
        self.download_tab = QPushButton("📥  Download")
        self.download_tab.setObjectName("NavTabActive")
        self.download_tab.setCursor(Qt.CursorShape.PointingHandCursor)

        self.history_tab = QPushButton("🕒  History")
        self.history_tab.setObjectName("NavTab")
        self.history_tab.setCursor(Qt.CursorShape.PointingHandCursor)

        self.playlists_tab = QPushButton("📑  Playlists")
        self.playlists_tab.setObjectName("NavTab")
        self.playlists_tab.setCursor(Qt.CursorShape.PointingHandCursor)

        self.settings_tab = QPushButton("⚙️  Settings")
        self.settings_tab.setObjectName("NavTab")
        self.settings_tab.setCursor(Qt.CursorShape.PointingHandCursor)

        sidebar_layout.addLayout(logo_layout)
        sidebar_layout.addSpacing(16)
        sidebar_layout.addWidget(self.download_tab)
        sidebar_layout.addWidget(self.history_tab)
        sidebar_layout.addWidget(self.playlists_tab)
        sidebar_layout.addWidget(self.settings_tab)
        sidebar_layout.addStretch()

        # Bottom Promo Card
        promo_card = QFrame()
        promo_card.setObjectName("PromoCard")

        promo_layout = QVBoxLayout(promo_card)
        promo_layout.setContentsMargins(16, 16, 16, 16)
        promo_layout.setSpacing(8)

        rocket_icon = QLabel("🚀")
        rocket_icon.setStyleSheet("font-size: 24px;")

        promo_title = QLabel("Fast. Simple.\nPowerful.")
        promo_title.setObjectName("PromoTitle")

        promo_sub = QLabel("Download videos and audio from 1000+ websites.")
        promo_sub.setObjectName("PromoSubtitle")
        promo_sub.setWordWrap(True)

        ver_badge = QLabel("v1.0.0")
        ver_badge.setObjectName("VersionBadge")
        ver_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        promo_layout.addWidget(rocket_icon)
        promo_layout.addWidget(promo_title)
        promo_layout.addWidget(promo_sub)
        promo_layout.addSpacing(6)
        promo_layout.addWidget(ver_badge, alignment=Qt.AlignmentFlag.AlignLeft)

        sidebar_layout.addWidget(promo_card)

        # ==========================================
        # 2. MAIN CONTENT CANVAS
        # ==========================================
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        content_widget = QWidget()
        scroll_area.setWidget(content_widget)

        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(28, 20, 28, 24)
        content_layout.setSpacing(16)

        # Top Right Header Buttons (Theme Toggle & Menu)
        top_bar = QHBoxLayout()
        top_bar.addStretch()

        self.theme_btn = QPushButton("🌙")
        self.theme_btn.setObjectName("SecondaryButton")
        self.theme_btn.setToolTip("Toggle Light/Dark Theme")
        self.theme_btn.setFixedSize(38, 38)
        self.theme_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        self.menu_btn = QPushButton("☰")
        self.menu_btn.setObjectName("SecondaryButton")
        self.menu_btn.setToolTip("Menu & Developer Contact")
        self.menu_btn.setFixedSize(38, 38)
        self.menu_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        top_bar.addWidget(self.theme_btn)
        top_bar.addWidget(self.menu_btn)

        # Component Cards
        self.url_section = URLSection()          # Step 1
        self.info_section = InfoSection()        # Step 2
        self.quality_section = QualitySection()  # Step 3
        self.output_section = OutputSection()    # Step 4
        self.status_section = StatusSection()    # Progress

        # Two-Column Row for Step 3 & Step 4
        steps_row = QHBoxLayout()
        steps_row.setSpacing(16)
        steps_row.addWidget(self.quality_section, stretch=1)
        steps_row.addWidget(self.output_section, stretch=1)

        # Assemble main content layout
        content_layout.addLayout(top_bar)
        content_layout.addWidget(self.url_section)
        content_layout.addWidget(self.info_section)
        content_layout.addLayout(steps_row)
        content_layout.addWidget(self.status_section)
        content_layout.addStretch()

        root_layout.addWidget(sidebar)
        root_layout.addWidget(scroll_area, stretch=1)

        # Convenient accessors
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

        # Header action buttons
        self.theme_btn.clicked.connect(self.toggle_theme)
        self.menu_btn.clicked.connect(self.show_app_menu)

        # Sidebar tabs
        self.settings_tab.clicked.connect(self.show_about_dialog)
        self.history_tab.clicked.connect(lambda: self.status_section.set_status("History feature active in current download session.", color="#4F46E5"))
        self.playlists_tab.clicked.connect(lambda: self.status_section.set_status("Playlist batch URL extraction active.", color="#4F46E5"))

        # Format selection signals
        self.quality_section.format_selected.connect(self._on_format_selected)
        self.quality_section.format_cleared.connect(self._on_format_cleared)

        # Download / Cancel button action handler
        self.download_button.clicked.connect(self._on_download_button_clicked)

    def toggle_theme(self):
        """Toggle dynamically between Light Theme and Dark Theme."""
        self.is_dark_theme = not self.is_dark_theme

        if self.is_dark_theme:
            self.setStyleSheet(DARK_THEME_QSS)
            self.theme_btn.setText("☀️")
            self.status_section.set_status("Dark Theme active.", color="#38BDF8")
        else:
            self.setStyleSheet(LIGHT_THEME_QSS)
            self.theme_btn.setText("🌙")
            self.status_section.set_status("Light Theme active.", color="#4F46E5")

    def show_app_menu(self):
        """Display popup menu for header menu button."""
        menu = QMenu(self)

        about_action = menu.addAction("ℹ️  About Universal Downloader")
        about_action.triggered.connect(self.show_about_dialog)

        folder_action = menu.addAction("📂  Open Download Folder")
        folder_action.triggered.connect(self._open_output_folder)

        github_action = menu.addAction("🌐  Visit GitHub Repository")
        github_action.triggered.connect(lambda: QDesktopServices.openUrl(QUrl("https://github.com/manuj8941/undown")))

        menu.addSeparator()

        contact_action = menu.addAction("✉️  Contact Developer (manuj8941@gmail.com)")
        contact_action.triggered.connect(lambda: QDesktopServices.openUrl(QUrl("mailto:manuj8941@gmail.com")))

        menu.exec(self.menu_btn.mapToGlobal(self.menu_btn.rect().bottomLeft()))

    def show_about_dialog(self):
        """Show About & Developer Contact modal dialog."""
        dialog = AboutDialog(self)
        dialog.exec()

    def _open_output_folder(self):
        """Open currently configured output directory in File Explorer."""
        folder = config_manager.get_output_folder()
        if os.path.exists(folder):
            os.startfile(folder)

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
        self.status_section.set_status("Analysis complete. Select a format to download.", color="#10B981")

    def _on_analysis_failed(self, error_message: str):
        """Handle metadata extraction failure gracefully."""
        self.url_section.set_loading(False)

        self.download_button.setEnabled(False)
        self.selected_format = None
        self.quality_section.reset_display()

        self.info_section.show_error(error_message)
        self.status_section.set_status("Analysis failed.", color="#EF4444")

    def _on_format_selected(self, format_dict: dict):
        """Enable Download button when a valid format is selected."""
        self.selected_format = format_dict
        if not self.is_downloading:
            self.download_button.setEnabled(True)
            container = format_dict.get("container", "").upper()
            self.status_section.set_status(f"Format selected ({container}). Ready to download.", color="#4F46E5")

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

        self.output_section.set_downloading_state(True)
        self.download_button.setEnabled(True)

        self.status_section.set_status("Starting download...", color="#4F46E5")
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
        self.status_section.percent_label.setText("100%")
        self.status_section.set_status("Completed! File saved successfully.", color="#10B981")
        self.output_section.update_free_space(output_dir)

    def _on_download_cancelled(self):
        """Handle download cancellation and return to Ready state."""
        self._unlock_ui()
        self.status_section.reset_progress()
        self.status_section.set_status("Ready", color="#4F46E5")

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
