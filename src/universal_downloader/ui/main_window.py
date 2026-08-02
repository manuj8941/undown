"""
Main Window for Universal Downloader Application.
Features Option 1 Dashboard 2-column layout, resizable QSplitter sidebar, clean history list with text eliding (...),
and native dark titlebar support.
"""

import os
import sys
import ctypes
from pathlib import Path
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices, QImage, QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QPushButton,
    QScrollArea,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

def apply_native_dark_titlebar(win_id: int, dark: bool):
    """Enable or disable native Windows 10/11 dark title bar using DWM API."""
    if sys.platform == "win32":
        try:
            hwnd = int(win_id)
            value = ctypes.c_int(1 if dark else 0)
            res = ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, 20, ctypes.byref(value), ctypes.sizeof(value)
            )
            if res != 0:
                ctypes.windll.dwmapi.DwmSetWindowAttribute(
                    hwnd, 19, ctypes.byref(value), ctypes.sizeof(value)
                )
        except Exception:
            pass


from universal_downloader import config_manager, history_manager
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
        self.resize(1280, 880)
        self.setMinimumSize(1040, 720)

        self.is_dark_theme = False
        self.setStyleSheet(LIGHT_THEME_QSS)

        self.analysis_worker = None
        self.download_worker = None
        self.selected_format = None
        self.last_download_info = {}
        self.is_downloading = False

        self._init_ui()
        self._wire_signals()
        self._reload_history_ui()

    def _init_ui(self):
        main_widget = QWidget()
        main_widget.setObjectName("CentralWidget")
        self.setCentralWidget(main_widget)

        root_layout = QHBoxLayout(main_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Horizontal Splitter for Stretchable Left Sidebar & Main Canvas
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setHandleWidth(2)
        root_layout.addWidget(splitter)

        # ==========================================
        # 1. LEFT NAVIGATION SIDEBAR (Resizable via QSplitter)
        # ==========================================
        sidebar = QFrame()
        sidebar.setObjectName("SidebarFrame")
        sidebar.setMinimumWidth(220)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(18, 20, 18, 20)
        sidebar_layout.setSpacing(12)

        # App Logo & Title
        logo_layout = QHBoxLayout()
        logo_layout.setSpacing(10)

        app_logo = QLabel("📥")
        app_logo.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #EC4899, stop:1 #8B5CF6); "
            "color: #FFFFFF; font-size: 16px; font-weight: 800; border-radius: 8px; padding: 6px;"
        )

        app_title = QLabel("Universal\nDownloader")
        app_title.setObjectName("AppLogoTitle")

        logo_layout.addWidget(app_logo)
        logo_layout.addWidget(app_title, stretch=1)

        # History Header & Clean Icon Clear Button
        history_header_row = QHBoxLayout()
        history_title = QLabel("🕒 History")
        history_title.setStyleSheet("font-weight: 700; font-size: 13px;")

        self.clear_history_btn = QPushButton("🗑️")
        self.clear_history_btn.setObjectName("ClearHistoryButton")
        self.clear_history_btn.setFixedSize(28, 28)
        self.clear_history_btn.setToolTip("Clear download history list")
        self.clear_history_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_history_btn.clicked.connect(self._clear_history_action)

        history_header_row.addWidget(history_title)
        history_header_row.addStretch()
        history_header_row.addWidget(self.clear_history_btn)

        # Download History List Widget
        self.history_list = QListWidget()
        self.history_list.setObjectName("HistoryList")
        self.history_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.history_list.setTextElideMode(Qt.TextElideMode.ElideRight)
        self.history_list.setWordWrap(False)
        self.history_list.setToolTip("Click any file item to play/open it directly!")
        self.history_list.itemDoubleClicked.connect(self._on_history_item_clicked)
        self.history_list.itemClicked.connect(self._on_history_item_clicked)

        # Bottom Promo Card
        promo_card = QFrame()
        promo_card.setObjectName("PromoCard")

        promo_layout = QVBoxLayout(promo_card)
        promo_layout.setContentsMargins(14, 14, 14, 14)
        promo_layout.setSpacing(6)

        rocket_icon = QLabel("🚀")
        rocket_icon.setStyleSheet("font-size: 22px;")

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
        promo_layout.addSpacing(4)
        promo_layout.addWidget(ver_badge, alignment=Qt.AlignmentFlag.AlignLeft)

        sidebar_layout.addLayout(logo_layout)
        sidebar_layout.addSpacing(6)
        sidebar_layout.addLayout(history_header_row)
        sidebar_layout.addWidget(self.history_list, stretch=1)
        sidebar_layout.addWidget(promo_card)

        # ==========================================
        # 2. MAIN CONTENT CANVAS (Option 1 Dashboard Layout)
        # ==========================================
        scroll_area = QScrollArea()
        scroll_area.setObjectName("CentralWidget")
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        content_widget = QWidget()
        content_widget.setObjectName("ContentWidget")
        scroll_area.setWidget(content_widget)

        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(22, 12, 22, 14)
        content_layout.setSpacing(12)

        # Top Right Header Buttons (Theme Toggle & Menu)
        top_bar = QHBoxLayout()
        top_bar.addStretch()

        self.theme_btn = QPushButton("🌙")
        self.theme_btn.setObjectName("SecondaryButton")
        self.theme_btn.setToolTip("Toggle Light/Dark Theme")
        self.theme_btn.setFixedSize(36, 36)
        self.theme_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        self.menu_btn = QPushButton("☰")
        self.menu_btn.setObjectName("SecondaryButton")
        self.menu_btn.setStyleSheet("font-size: 16px; font-weight: 800;")
        self.menu_btn.setToolTip("Menu & About App")
        self.menu_btn.setFixedSize(36, 36)
        self.menu_btn.setCursor(Qt.CursorShape.PointingHandCursor)


        top_bar.addWidget(self.theme_btn)
        top_bar.addWidget(self.menu_btn)

        # Component Cards
        self.url_section = URLSection()          # Step 1: Top Banner
        self.info_section = InfoSection()        # Step 2: Video Info
        self.quality_section = QualitySection()  # Step 3: Format Select
        self.output_section = OutputSection()    # Step 4: Output & Action
        self.status_section = StatusSection()    # Progress Bar

        # 2-Column Dashboard Middle Row
        dashboard_row = QHBoxLayout()
        dashboard_row.setSpacing(14)

        # Left Column: Step 2 (Video Info) + Step 3 (Format Selection)
        left_column = QVBoxLayout()
        left_column.setSpacing(12)
        left_column.addWidget(self.info_section)
        left_column.addWidget(self.quality_section)

        # Right Column: Step 4 (Output Destination & Download Action)
        right_column = QVBoxLayout()
        right_column.setSpacing(12)
        right_column.addWidget(self.output_section, stretch=1)

        dashboard_row.addLayout(left_column, stretch=1)
        dashboard_row.addLayout(right_column, stretch=1)

        # Assemble main content layout
        content_layout.addLayout(top_bar)
        content_layout.addWidget(self.url_section)
        content_layout.addLayout(dashboard_row)
        content_layout.addWidget(self.status_section)
        content_layout.addStretch()

        # Add to splitter with ratio
        splitter.addWidget(sidebar)
        splitter.addWidget(scroll_area)
        splitter.setCollapsible(0, False)
        splitter.setCollapsible(1, False)
        splitter.setSizes([260, 1000])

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

        # Format selection signals
        self.quality_section.format_selected.connect(self._on_format_selected)
        self.quality_section.format_cleared.connect(self._on_format_cleared)

        # Download / Cancel button action handler
        self.download_button.clicked.connect(self._on_download_button_clicked)

    def _reload_history_ui(self):
        """Populate sidebar history list widget from history_manager."""
        self.history_list.clear()
        history = history_manager.load_history()

        if not history:
            placeholder_item = QListWidgetItem("No recent downloads yet.")
            placeholder_item.setFlags(Qt.ItemFlag.NoItemFlags)
            placeholder_item.setForeground(Qt.GlobalColor.gray)
            self.history_list.addItem(placeholder_item)
            return

        for item in history:
            title = item.get("title", "Downloaded Video")
            file_path = item.get("file_path", "")
            fmt_str = item.get("format", "")

            display_text = f"🎬 {title}"
            if fmt_str:
                display_text += f" ({fmt_str})"

            list_item = QListWidgetItem(display_text)
            list_item.setData(Qt.ItemDataRole.UserRole, file_path)
            list_item.setToolTip(f"Title: {title}\nFile: {file_path}\nClick to play/open directly!")
            self.history_list.addItem(list_item)

    def _on_history_item_clicked(self, item: QListWidgetItem):
        """Play or open file directly when clicked in history list."""
        file_path = item.data(Qt.ItemDataRole.UserRole)
        if file_path and os.path.exists(file_path):
            try:
                os.startfile(file_path)
                self.status_section.set_status(f"Opening file: {os.path.basename(file_path)}", color="#10B981")
            except Exception as e:
                self.status_section.set_status(f"Could not open file: {e}", color="#EF4444")
        elif file_path:
            self.status_section.set_status("File not found or moved from destination.", color="#EF4444")

    def _clear_history_action(self):
        """Clear all download history entries."""
        history_manager.clear_history()
        self._reload_history_ui()
        self.status_section.set_status("Download history cleared.", color="#4F46E5" if not self.is_dark_theme else "#A5B4FC")

    def showEvent(self, event):
        """Ensure native titlebar matches theme when window is shown."""
        super().showEvent(event)
        apply_native_dark_titlebar(self.winId(), self.is_dark_theme)

    def toggle_theme(self):
        """Toggle dynamically between Light Theme and Dark Theme."""
        self.is_dark_theme = not self.is_dark_theme
        apply_native_dark_titlebar(self.winId(), self.is_dark_theme)

        if self.is_dark_theme:
            self.setStyleSheet(DARK_THEME_QSS)
            self.theme_btn.setText("☀️")
            self.status_section.set_status("Dark Theme active.", color="#A5B4FC")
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
        self.last_download_info = {}
        self.status_section.set_status("Analyzing URL metadata...")
        self.status_section.reset_progress()
        self.info_section.show_loading()
        self.quality_section.reset_display()

        # Stop existing worker signals safely if running
        if self.analysis_worker and self.analysis_worker.isRunning():
            try:
                self.analysis_worker.analysis_finished.disconnect()
                self.analysis_worker.analysis_error.disconnect()
            except Exception:
                pass

        # Launch background AnalysisWorker
        self.analysis_worker = AnalysisWorker(url, self)
        self.analysis_worker.analysis_finished.connect(self._on_analysis_success)
        self.analysis_worker.analysis_error.connect(self._on_analysis_failed)
        self.analysis_worker.start()

    def _on_analysis_success(self, metadata: dict, thumb_bytes: bytes):
        """Handle successful metadata extraction."""
        self.url_section.set_loading(False)
        self.last_download_info["title"] = metadata.get("title", "Media File")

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
            res = format_dict.get("resolution") or format_dict.get("bitrate") or ""
            self.last_download_info["format_str"] = f"{res} {container}".strip()
            self.status_section.set_status(f"Format selected ({container}). Ready to download.", color="#4F46E5" if not self.is_dark_theme else "#A5B4FC")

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

        self.status_section.set_status("Starting download...", color="#4F46E5" if not self.is_dark_theme else "#A5B4FC")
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

    def _on_download_finished(self, output_dir: str, actual_file_path: str = ""):
        """Handle successful download completion."""
        self._unlock_ui()
        self.status_section.progress_bar.setValue(100)
        self.status_section.percent_label.setText("100%")
        self.status_section.set_status("Completed! File saved successfully.", color="#10B981")
        self.output_section.update_free_space(output_dir)

        # Record downloaded file entry to History
        title = self.last_download_info.get("title", "Downloaded Video")
        fmt_str = self.last_download_info.get("format_str", "")

        # Use actual file path if emitted directly by worker
        downloaded_file = actual_file_path
        if not downloaded_file or not os.path.exists(downloaded_file):
            if os.path.exists(output_dir):
                files = [os.path.join(output_dir, f) for f in os.listdir(output_dir) if os.path.isfile(os.path.join(output_dir, f)) and not f.endswith((".part", ".ytdl", ".temp"))]
                if files:
                    files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
                    downloaded_file = files[0]

        if downloaded_file:
            history_manager.add_history_item(title, downloaded_file, fmt_str)
            self._reload_history_ui()


    def _on_download_cancelled(self):
        """Handle download cancellation and return to Ready state."""
        self._unlock_ui()
        self.status_section.reset_progress()
        self.status_section.set_status("Ready", color="#4F46E5" if not self.is_dark_theme else "#A5B4FC")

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
