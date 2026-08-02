"""
Output Folder and Download Action Component.
Contains output directory selection, browse button, and download button.
"""

from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout

from universal_downloader import config_manager


class OutputSection(QFrame):
    """Component for specifying output destination and triggering download action."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        # Output Folder Row
        title_label = QLabel("📁 Output Destination")
        title_label.setObjectName("SectionTitle")

        folder_layout = QHBoxLayout()
        folder_layout.setSpacing(12)

        self.output_input = QLineEdit()
        # Load saved folder from config.json
        saved_dir = config_manager.get_output_folder()
        self.output_input.setText(saved_dir)
        self.output_input.textChanged.connect(self._on_output_path_changed)

        self.browse_button = QPushButton("📂 Browse...")
        self.browse_button.setObjectName("SecondaryButton")
        self.browse_button.setFixedWidth(110)
        self.browse_button.clicked.connect(self._on_browse_clicked)

        folder_layout.addWidget(self.output_input, stretch=1)
        folder_layout.addWidget(self.browse_button)

        # Download / Action Button
        self.download_button = QPushButton("⬇️ Download Media")
        self.download_button.setObjectName("DownloadButton")
        self.download_button.setEnabled(False)

        layout.addWidget(title_label)
        layout.addLayout(folder_layout)
        layout.addWidget(self.download_button)

    def set_downloading_state(self, is_downloading: bool):
        """Toggle button state between Download and Cancel modes."""
        if is_downloading:
            self.download_button.setText("❌ Cancel Download")
            self.download_button.setObjectName("CancelButton")
        else:
            self.download_button.setText("⬇️ Download Media")
            self.download_button.setObjectName("DownloadButton")

        # Refresh style
        self.download_button.style().unpolish(self.download_button)
        self.download_button.style().polish(self.download_button)

    def _on_browse_clicked(self):
        """Open directory dialog for selecting output folder and save to config."""
        current_path = self.output_input.text() or str(Path.home())
        selected_dir = QFileDialog.getExistingDirectory(
            self,
            "Select Output Directory",
            current_path
        )
        if selected_dir:
            self.output_input.setText(selected_dir)
            config_manager.set_output_folder(selected_dir)

    def _on_output_path_changed(self, text: str):
        """Save manual path changes to config.json if directory exists."""
        clean_path = text.strip()
        if clean_path and Path(clean_path).is_dir():
            config_manager.set_output_folder(clean_path)
