"""
Quality Selection Section Component.
Step 3: Choose format card with circular step badge, format category tabs (Video/Audio), and dropdown/list.
"""

from typing import Any, Dict, List
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QComboBox, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout


class QualitySection(QFrame):
    """Step 3 Card Component for format selection with Video and Audio tabs."""

    # Signals
    format_selected = Signal(dict)
    format_cleared = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self.raw_video_formats = []
        self.raw_audio_formats = []
        self.current_tab = "video"
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(10)


        # Header with circular step badge (3)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        badge = QLabel("3")
        badge.setObjectName("StepBadge")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel("Choose format")
        title_label.setObjectName("SectionTitle")

        header_layout.addWidget(badge)
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        # Category Tabs Row (Video / Audio)
        tabs_layout = QHBoxLayout()
        tabs_layout.setSpacing(8)

        self.video_tab = QPushButton("Video")
        self.video_tab.setObjectName("FormatTabActive")
        self.video_tab.setCursor(Qt.CursorShape.PointingHandCursor)
        self.video_tab.clicked.connect(lambda: self._switch_tab("video"))

        self.audio_tab = QPushButton("Audio")
        self.audio_tab.setObjectName("FormatTab")
        self.audio_tab.setCursor(Qt.CursorShape.PointingHandCursor)
        self.audio_tab.clicked.connect(lambda: self._switch_tab("audio"))

        tabs_layout.addWidget(self.video_tab)
        tabs_layout.addWidget(self.audio_tab)
        tabs_layout.addStretch()

        # Dropdown / List Combo
        self.quality_combo = QComboBox()
        self.quality_combo.currentIndexChanged.connect(self._on_selection_changed)

        layout.addLayout(header_layout)
        layout.addLayout(tabs_layout)
        layout.addWidget(self.quality_combo)

        self.reset_display()

    def _switch_tab(self, category: str):
        """Switch between Video and Audio format lists."""
        self.current_tab = category
        if category == "video":
            self.video_tab.setObjectName("FormatTabActive")
            self.audio_tab.setObjectName("FormatTab")
        else:
            self.video_tab.setObjectName("FormatTab")
            self.audio_tab.setObjectName("FormatTabActive")

        self.video_tab.style().unpolish(self.video_tab)
        self.video_tab.style().polish(self.video_tab)
        self.audio_tab.style().unpolish(self.audio_tab)
        self.audio_tab.style().polish(self.audio_tab)

        self._update_combo_items()

    def reset_display(self):
        """Reset component to default state."""
        self.raw_video_formats = []
        self.raw_audio_formats = []
        self.quality_combo.blockSignals(True)
        self.quality_combo.clear()
        self.quality_combo.addItem("-- Analyze URL to load available formats --", userData=None)
        self.quality_combo.setEnabled(False)
        self.quality_combo.blockSignals(False)
        self.format_cleared.emit()

    def populate_formats(self, video_formats: List[Dict[str, Any]], audio_formats: List[Dict[str, Any]]):
        """Store extracted formats and populate active tab items."""
        self.raw_video_formats = video_formats
        self.raw_audio_formats = audio_formats
        self._update_combo_items()

    def _update_combo_items(self):
        """Populate combo box based on active tab."""
        self.quality_combo.blockSignals(True)
        self.quality_combo.clear()

        formats = self.raw_video_formats if self.current_tab == "video" else self.raw_audio_formats

        if not formats:
            self.quality_combo.addItem(f"-- No {self.current_tab.capitalize()} Formats Available --", userData=None)
            self.quality_combo.setEnabled(False)
        else:
            self.quality_combo.addItem(f"-- Select a {self.current_tab.capitalize()} Format --", userData=None)
            for fmt in formats:
                label = f"{fmt['label']}"
                self.quality_combo.addItem(label, userData=fmt)
            self.quality_combo.setEnabled(True)

        self.quality_combo.setCurrentIndex(0)
        self.quality_combo.blockSignals(False)
        self.format_cleared.emit()

    def get_selected_format(self) -> Any:
        """Return selected format object."""
        return self.quality_combo.currentData()

    def _on_selection_changed(self, index: int):
        """Handle format selection change."""
        selected_fmt = self.quality_combo.currentData()
        if selected_fmt and isinstance(selected_fmt, dict):
            self.format_selected.emit(selected_fmt)
        else:
            self.format_cleared.emit()
