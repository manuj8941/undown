"""
URL Section Component.
Contains URL input textbox and Analyze button with loading state support.
"""

from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout


class URLSection(QFrame):
    """Component for URL entry and metadata analysis trigger."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(10)

        # Label with Icon
        title_label = QLabel("🔗 Media URL")
        title_label.setObjectName("SectionTitle")

        # Input + Analyze Button row
        input_layout = QHBoxLayout()
        input_layout.setSpacing(12)

        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Paste video or playlist URL here (e.g., https://www.youtube.com/watch?v=...)")
        self.url_input.setClearButtonEnabled(True)

        self.analyze_button = QPushButton("🔍 Analyze")
        self.analyze_button.setObjectName("AnalyzeButton")
        self.analyze_button.setFixedWidth(120)

        input_layout.addWidget(self.url_input, stretch=1)
        input_layout.addWidget(self.analyze_button)

        layout.addWidget(title_label)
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
