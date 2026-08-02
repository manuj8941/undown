"""
URL Section Component.
Step 1: Paste a video link entry card with circular step badge and Analyze button.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout


class URLSection(QFrame):
    """Step 1 Card Component for URL entry and metadata analysis."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(10)


        # Header layout with circular step badge (1)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        badge = QLabel("1")
        badge.setObjectName("StepBadge")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel("Paste a video link")
        title_label.setObjectName("SectionTitle")

        header_layout.addWidget(badge)
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        # Input + Analyze Button row
        input_layout = QHBoxLayout()
        input_layout.setSpacing(12)

        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://www.youtube.com/watch?v=...")
        self.url_input.setClearButtonEnabled(True)

        self.analyze_button = QPushButton("🔍 Analyze")
        self.analyze_button.setObjectName("AnalyzeButton")
        self.analyze_button.setFixedWidth(120)

        input_layout.addWidget(self.url_input, stretch=1)
        input_layout.addWidget(self.analyze_button)

        layout.addLayout(header_layout)
        layout.addLayout(input_layout)

    def set_loading(self, loading: bool):
        """Toggle loading state on Analyze button."""
        if loading:
            self.analyze_button.setText("⏳ Analyzing...")
            self.analyze_button.setEnabled(False)
            self.url_input.setEnabled(False)
        else:
            self.analyze_button.setText("🔍 Analyze")
            self.analyze_button.setEnabled(True)
            self.url_input.setEnabled(True)
