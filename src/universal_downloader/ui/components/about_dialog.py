"""
About App & Developer Contact Modal Dialog Component.
"""

import os
from pathlib import Path
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

from universal_downloader import config_manager


class AboutDialog(QDialog):
    """Modal Dialog displaying application information, developer contact, and repository links."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About Universal Downloader")
        self.setFixedSize(480, 360)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowContextHelpButtonHint)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(16)

        # Header Logo & Title
        header_layout = QHBoxLayout()
        header_layout.setSpacing(14)

        logo = QLabel("📥")
        logo.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #F43F5E, stop:1 #8B5CF6); "
            "color: #FFFFFF; font-size: 28px; border-radius: 12px; padding: 10px;"
        )

        title_box = QVBoxLayout()
        title_box.setSpacing(2)

        app_name = QLabel("Universal Downloader")
        app_name.setStyleSheet("font-size: 18px; font-weight: 800; color: #0F172A;")

        ver_label = QLabel("v1.0.0 • Fast. Simple. Powerful.")
        ver_label.setStyleSheet("font-size: 12.5px; color: #4F46E5; font-weight: 600;")

        title_box.addWidget(app_name)
        title_box.addWidget(ver_label)

        header_layout.addWidget(logo)
        header_layout.addLayout(title_box, stretch=1)

        # Description
        desc_label = QLabel(
            "A high-performance, modern media downloader application for YouTube "
            "and 1000+ websites powered by yt-dlp & PySide6."
        )
        desc_label.setStyleSheet("color: #475569; font-size: 13px; line-height: 1.4;")
        desc_label.setWordWrap(True)

        # Developer Contact Card
        contact_card = QFrame()
        contact_card.setObjectName("InnerBox")

        card_layout = QVBoxLayout(contact_card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(8)

        card_title = QLabel("👤 Developer Contact & Support")
        card_title.setStyleSheet("font-weight: 700; color: #0F172A; font-size: 13px;")

        developer_info = QLabel(
            "• <b>Developer:</b> Manuj<br>"
            "• <b>Email:</b> <a href='mailto:manuj8941@gmail.com' style='color: #4F46E5;'>manuj8941@gmail.com</a><br>"
            "• <b>GitHub:</b> <a href='https://github.com/manuj8941/undown' style='color: #4F46E5;'>manuj8941/undown</a>"
        )
        developer_info.setStyleSheet("color: #334155; font-size: 12.5px;")
        developer_info.setOpenExternalLinks(True)

        card_layout.addWidget(card_title)
        card_layout.addWidget(developer_info)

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
        close_btn.clicked.connect(self.accept)

        button_layout.addWidget(github_btn)
        button_layout.addWidget(folder_btn)
        button_layout.addWidget(close_btn)

        layout.addLayout(header_layout)
        layout.addWidget(desc_label)
        layout.addWidget(contact_card)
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
