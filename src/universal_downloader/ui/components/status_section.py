"""
Status Section Component.
Progress card displaying minimal progress bar, percentage readout, download speed, and status indicator.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout


class StatusSection(QFrame):
    """Progress Card Component displaying download progress bar and status message."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 12, 18, 12)
        layout.setSpacing(8)


        # Progress Header + Percentage Row
        header_row = QHBoxLayout()
        progress_title = QLabel("Progress")
        progress_title.setObjectName("SectionTitle")

        self.percent_label = QLabel("0%")
        self.percent_label.setStyleSheet("font-weight: 700; color: #0F172A; font-size: 13px;")

        header_row.addWidget(progress_title)
        header_row.addStretch()
        header_row.addWidget(self.percent_label)

        # Minimal Progress Bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)

        # Status row
        status_row = QHBoxLayout()
        status_row.setSpacing(8)

        status_title = QLabel("🟢 Status:")
        status_title.setStyleSheet("color: #10B981; font-weight: 700; font-size: 12.5px;")

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("StatusLabel")

        self.sub_status_label = QLabel("Paste a link and click Analyze to get started.")
        self.sub_status_label.setStyleSheet("color: #94A3B8; font-size: 12.5px;")

        status_row.addWidget(status_title)
        status_row.addWidget(self.status_label)
        status_row.addWidget(self.sub_status_label, stretch=1)

        layout.addLayout(header_row)
        layout.addWidget(self.progress_bar)
        layout.addLayout(status_row)

    def reset_progress(self):
        """Reset progress bar and status."""
        self.progress_bar.setValue(0)
        self.percent_label.setText("0%")
        self.status_label.setText("Ready")
        self.status_label.setStyleSheet("color: #4F46E5; font-weight: 700;")
        self.sub_status_label.setText("Paste a link and click Analyze to get started.")

    def update_progress(self, percent: float, speed_str: str, eta_str: str, status_msg: str = ""):
        """Update progress bar, percentage label, speed, and status."""
        int_val = max(0, min(100, int(percent)))
        self.progress_bar.setValue(int_val)
        self.percent_label.setText(f"{int_val}%")

        if status_msg:
            self.status_label.setText(status_msg)
            self.sub_status_label.setText("")
        else:
            self.status_label.setText(f"Downloading... {percent:.1f}%")
            self.sub_status_label.setText(f"🚀 Speed: {speed_str}  |  ⏱️ ETA: {eta_str}")

        self.status_label.setStyleSheet("color: #4F46E5; font-weight: 700;")

    def set_status(self, text: str, color: str = "#4F46E5"):
        """Set status label text and color."""
        self.status_label.setText(text)
        self.status_label.setStyleSheet(f"color: {color}; font-weight: 700;")
        self.sub_status_label.setText("")
