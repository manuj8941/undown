"""
About App & Developer Contact Modal Dialog Component.
"""

import os
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

from universal_downloader import config_manager


class AboutDialog(QDialog):
    """Modal Dialog displaying application information, developer quote, contact details, and repository links."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About Universal Downloader")
        self.setFixedSize(500, 390)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowCloseButtonHint)

        if parent:
            self.setStyleSheet(parent.styleSheet())
            if hasattr(parent, "is_dark_theme") and parent.is_dark_theme:
                from universal_downloader.ui.main_window import apply_native_dark_titlebar
                apply_native_dark_titlebar(self.winId(), True)


        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 20)
        layout.setSpacing(14)

        # Header Logo & Title
        header_layout = QHBoxLayout()
        header_layout.setSpacing(14)

        logo = QLabel("📥")
        logo.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #EC4899, stop:1 #8B5CF6); "
            "color: #FFFFFF; font-size: 28px; border-radius: 12px; padding: 10px;"
        )

        title_box = QVBoxLayout()
        title_box.setSpacing(2)

        app_name = QLabel("Universal Downloader")
        app_name.setStyleSheet("font-size: 18px; font-weight: 800;")

        ver_label = QLabel("v1.0.0 • Fast. Simple. Powerful.")
        ver_label.setStyleSheet("font-size: 12.5px; color: #818CF8; font-weight: 600;")

        title_box.addWidget(app_name)
        title_box.addWidget(ver_label)

        header_layout.addWidget(logo)
        header_layout.addLayout(title_box, stretch=1)

        # Description
        desc_label = QLabel(
            "A high-performance, modern media downloader application for YouTube "
            "and 1000+ video websites powered by yt-dlp & PySide6."
        )
        desc_label.setStyleSheet("font-size: 13px; line-height: 1.4;")
        desc_label.setWordWrap(True)

        # Developer Quote & Contact Card
        card = QFrame()
        card.setObjectName("InnerBox")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(8)

        quote_label = QLabel("💬 \"I enjoy building software that solves problems without creating new ones.\"")
        quote_label.setStyleSheet("font-style: italic; font-weight: 600; font-size: 12.5px; line-height: 1.35;")
        quote_label.setWordWrap(True)

        contact_info = QLabel(
            "👤 <b>Developer:</b> Manuj<br>"
            "✉️ <b>Email:</b> <a href='mailto:manuj8941@gmail.com' style='color: #818CF8;'>manuj8941@gmail.com</a><br>"
            "🌐 <b>GitHub:</b> <a href='https://github.com/manuj8941/undown' style='color: #818CF8;'>manuj8941/undown</a>"
        )
        contact_info.setStyleSheet("font-size: 12.5px;")
        contact_info.setOpenExternalLinks(True)

        card_layout.addWidget(quote_label)
        card_layout.addSpacing(4)
        card_layout.addWidget(contact_info)

        # Bottom Buttons Row
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        github_btn = QPushButton("🌐 Visit GitHub")
        github_btn.setObjectName("SecondaryButton")
        github_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        github_btn.clicked.connect(self._open_github)

        folder_btn = QPushButton("📂 Open Downloads")
        folder_btn.setObjectName("SecondaryButton")
        folder_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        folder_btn.clicked.connect(self._open_folder)

        close_btn = QPushButton("Close")
        close_btn.setObjectName("AnalyzeButton")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.close)

        button_layout.addWidget(github_btn)
        button_layout.addWidget(folder_btn)
        button_layout.addWidget(close_btn)

        layout.addLayout(header_layout)
        layout.addWidget(desc_label)
        layout.addWidget(card)
        layout.addStretch()
        layout.addLayout(button_layout)

    def _open_github(self):
        """Open GitHub repository link in default browser."""
        QDesktopServices.openUrl(QUrl("https://github.com/manuj8941/undown"))

    def _open_folder(self):
        """Open local downloads output directory in File Explorer."""
        folder = config_manager.get_output_folder()
        if os.path.exists(folder):
            os.startfile(folder)
