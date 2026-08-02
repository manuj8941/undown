"""
Status Section Component.
Displays progress bar, percentage, download speed, ETA, and status indicator label.
"""

from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout


class StatusSection(QFrame):
    """Component displaying download progress bar, speed, ETA, and application status."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(10)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setFormat("%p%")

        # Status text row
        status_row = QHBoxLayout()
        status_row.setSpacing(8)

        status_title = QLabel("⚡ Status:")
        status_title.setStyleSheet("color: #94A3B8; font-weight: 600; font-size: 13px;")

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("StatusLabel")

        status_row.addWidget(status_title)
        status_row.addWidget(self.status_label, stretch=1)

        layout.addWidget(self.progress_bar)
        layout.addLayout(status_row)

    def reset_progress(self):
        """Reset progress bar and status to initial state."""
        self.progress_bar.setValue(0)
        self.status_label.setText("Ready")
        self.status_label.setStyleSheet("color: #38BDF8; font-weight: 600;")

    def update_progress(self, percent: float, speed_str: str, eta_str: str, status_msg: str = ""):
        """Update progress bar percentage, speed, ETA, and status label."""
        int_val = max(0, min(100, int(percent)))
        self.progress_bar.setValue(int_val)

        if status_msg:
            full_msg = status_msg
        else:
            full_msg = f"Downloading... {percent:.1f}% | 🚀 Speed: {speed_str} | ⏱️ ETA: {eta_str}"

        self.status_label.setText(full_msg)
        self.status_label.setStyleSheet("color: #38BDF8; font-weight: 600;")

    def set_status(self, text: str, color: str = "#38BDF8"):
        """Set custom status label text and color."""
        self.status_label.setText(text)
        self.status_label.setStyleSheet(f"color: {color}; font-weight: 600;")
