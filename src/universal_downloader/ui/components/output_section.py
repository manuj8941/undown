"""
Output Folder and Download Action Component.
Step 4: Output destination card with circular step badge, disk free space indicator, gradient download button, and privacy notice.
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
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(10)


        # Header with circular step badge (4)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        badge = QLabel("4")
        badge.setObjectName("StepBadge")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel("Output destination")
        title_label.setObjectName("SectionTitle")

        header_layout.addWidget(badge)
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        # Output Folder Row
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

        # Main Download Button
        self.download_button = QPushButton("📥 Download Media")
        self.download_button.setObjectName("DownloadButton")
        self.download_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.download_button.setEnabled(False)

        # Security/Privacy Notice Card
        notice_card = QFrame()
        notice_card.setObjectName("SecurityCard")
        notice_layout = QHBoxLayout(notice_card)
        notice_layout.setContentsMargins(14, 10, 14, 10)
        notice_layout.setSpacing(10)

        shield_icon = QLabel("🛡️")
        shield_icon.setStyleSheet("font-size: 16px;")

        notice_text = QLabel("We do not host or upload any content. All downloads are saved to your device.")
        notice_text.setStyleSheet("color: #64748B; font-size: 12px; font-weight: 500;")
        notice_text.setWordWrap(True)

        notice_layout.addWidget(shield_icon)
        notice_layout.addWidget(notice_text, stretch=1)

        layout.addLayout(header_layout)
        layout.addLayout(folder_layout)
        layout.addWidget(self.free_space_label)
        layout.addWidget(self.download_button)
        layout.addWidget(notice_card)

    def update_free_space(self, target_path: str):
        """Calculate and display free disk space for chosen folder."""
        try:
            clean_path = target_path.strip() or str(Path.home())
            target_dir = Path(clean_path)
            if not target_dir.exists():
                target_dir = Path.home()

            usage = shutil.disk_usage(target_dir)
            free_gb = usage.free / (1024 ** 3)
            self.free_space_label.setText(f"🟢 {free_gb:.1f} GB free")
            self.free_space_label.setStyleSheet("color: #10B981; font-weight: 600; font-size: 12px;")
        except Exception:
            self.free_space_label.setText("🟢 Available destination ready")

    def set_downloading_state(self, is_downloading: bool):
        """Toggle button state between Download and Cancel modes."""
        if is_downloading:
            self.download_button.setText("❌ Cancel Download")
            self.download_button.setObjectName("CancelButton")
        else:
            self.download_button.setText("📥 Download Media")
            self.download_button.setObjectName("DownloadButton")

        self.download_button.style().unpolish(self.download_button)
        self.download_button.style().polish(self.download_button)

    def _on_browse_clicked(self):
        """Open folder picker dialog."""
        current_path = self.output_input.text() or str(Path.home())
        selected_dir = QFileDialog.getExistingDirectory(
            self,
            "Select Output Directory",
            current_path
        )
        if selected_dir:
            self.output_input.setText(selected_dir)
            config_manager.set_output_folder(selected_dir)
            self.update_free_space(selected_dir)

    def _on_output_path_changed(self, text: str):
        """Save manual path changes to config."""
        clean_path = text.strip()
        if clean_path and Path(clean_path).is_dir():
            config_manager.set_output_folder(clean_path)
            self.update_free_space(clean_path)
