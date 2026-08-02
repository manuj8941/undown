"""
Output Folder and Download Action Component.
Step 4: Output destination card with disk free space indicator, download summary card, gradient download button, and privacy notice.
"""

import shutil
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout

from universal_downloader import config_manager


class OutputSection(QFrame):
    """Step 4 Card Component for output location, disk space status, and main Download trigger."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        # Header with circular step badge (4)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        badge = QLabel("4")
        badge.setObjectName("StepBadge")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel("Output & Download")
        title_label.setObjectName("SectionTitle")

        header_layout.addWidget(badge)
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        # Output Folder Picker Row
        folder_label = QLabel("Save Destination:")
        folder_label.setStyleSheet("font-weight: 600; font-size: 12.5px; color: #475569;")

        folder_layout = QHBoxLayout()
        folder_layout.setSpacing(10)

        self.output_input = QLineEdit()
        saved_dir = config_manager.get_output_folder()
        self.output_input.setText(saved_dir)
        self.output_input.textChanged.connect(self._on_output_path_changed)

        self.browse_button = QPushButton("📁 Browse")
        self.browse_button.setObjectName("SecondaryButton")
        self.browse_button.setFixedWidth(100)
        self.browse_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.browse_button.clicked.connect(self._on_browse_clicked)

        folder_layout.addWidget(self.output_input, stretch=1)
        folder_layout.addWidget(self.browse_button)

        # Disk space free label
        self.free_space_label = QLabel("🟢 Checking disk space...")
        self.free_space_label.setStyleSheet("color: #10B981; font-weight: 600; font-size: 12px;")
        self.update_free_space(saved_dir)

        # Download Features & Quick Info Box
        info_card = QFrame()
        info_card.setObjectName("InnerBox")
        info_layout = QVBoxLayout(info_card)
        info_layout.setContentsMargins(14, 12, 14, 12)
        info_layout.setSpacing(6)

        info_title = QLabel("⚡ High-Speed Extraction Active")
        info_title.setObjectName("InfoCardTitle")
        info_title.setStyleSheet("font-weight: 700; font-size: 12.5px;")

        info_sub = QLabel(
            "• Direct multi-threaded stream merger<br>"
            "• Automatic FFmpeg audio + video muxing<br>"
            "• Ultra-fast 1080p / 4K Ultra HD output"
        )
        info_sub.setObjectName("InfoCardSub")
        info_sub.setStyleSheet("font-size: 11.5px; line-height: 1.4;")

        info_layout.addWidget(info_title)
        info_layout.addWidget(info_sub)

        # Main Download Button
        self.download_button = QPushButton("📥 Download Media")
        self.download_button.setObjectName("DownloadButton")
        self.download_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.download_button.setEnabled(False)

        # Security/Privacy Notice Card
        notice_card = QFrame()
        notice_card.setObjectName("InnerBox")
        notice_layout = QHBoxLayout(notice_card)
        notice_layout.setContentsMargins(12, 10, 12, 10)
        notice_layout.setSpacing(10)

        shield_icon = QLabel("🛡️")
        shield_icon.setStyleSheet("font-size: 16px;")

        notice_text = QLabel("100% Secure & Private. Downloads are saved directly to your local drive.")
        notice_text.setObjectName("NoticeText")
        notice_text.setStyleSheet("font-size: 11.5px; font-weight: 500;")
        notice_text.setWordWrap(True)


        notice_layout.addWidget(shield_icon)
        notice_layout.addWidget(notice_text, stretch=1)

        layout.addLayout(header_layout)
        layout.addWidget(folder_label)
        layout.addLayout(folder_layout)
        layout.addWidget(self.free_space_label)
        layout.addWidget(info_card)
        layout.addStretch()
        layout.addWidget(self.download_button)
        layout.addWidget(notice_card)

    def update_free_space(self, target_path: str):
        """Calculate and display free disk space for chosen folder."""
        try:
            clean_path = target_path.strip() or str(Path.home())
            target_dir = Path(clean_path)
            if not target_dir.exists():
                target_dir = Path.home()

            stat = shutil.disk_usage(target_dir)
            free_gb = stat.free / (1024 ** 3)
            self.free_space_label.setText(f"🟢 <b>{free_gb:.1f} GB</b> disk space free")
            self.free_space_label.setStyleSheet("color: #10B981; font-weight: 600; font-size: 12px;")
        except Exception:
            self.free_space_label.setText("⚪ Disk space unknown")
            self.free_space_label.setStyleSheet("color: #64748B; font-weight: 500; font-size: 12px;")

    def _on_browse_clicked(self):
        """Open QFileDialog to select destination folder."""
        current_dir = self.output_input.text().strip() or str(Path.home())
        chosen_dir = QFileDialog.getExistingDirectory(
            self,
            "Select Output Download Folder",
            current_dir
        )
        if chosen_dir:
            self.output_input.setText(chosen_dir)
            config_manager.set_output_folder(chosen_dir)
            self.update_free_space(chosen_dir)

    def _on_output_path_changed(self, text: str):
        """Handle manual text editing in output path field."""
        if text.strip() and Path(text.strip()).exists():
            config_manager.set_output_folder(text.strip())
            self.update_free_space(text.strip())

    def set_downloading_state(self, is_downloading: bool):
        """Toggle button styling between Download Media and Cancel Download."""
        if is_downloading:
            self.download_button.setText("🛑 Cancel Download")
            self.download_button.setObjectName("CancelButton")
        else:
            self.download_button.setText("📥 Download Media")
            self.download_button.setObjectName("DownloadButton")

        # Force stylesheet re-evaluation
        self.download_button.style().unpolish(self.download_button)
        self.download_button.style().polish(self.download_button)
