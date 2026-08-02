"""
Quality Selection Section Component.
Displays extracted Video and Audio formats grouped cleanly in a dropdown.
"""

from typing import Any, Dict, List
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox, QFrame, QHBoxLayout, QLabel, QVBoxLayout


class QualitySection(QFrame):
    """Component for selecting a single Video or Audio quality format."""

    # Signals
    format_selected = Signal(dict)
    format_cleared = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(10)

        title_label = QLabel("⚙️ Download Options")
        title_label.setObjectName("SectionTitle")

        combo_layout = QHBoxLayout()
        combo_layout.setSpacing(12)

        combo_label = QLabel("Format / Quality:")
        combo_label.setStyleSheet("font-weight: 500; color: #CBD5E1;")

        self.quality_combo = QComboBox()
        self.quality_combo.currentIndexChanged.connect(self._on_selection_changed)

        combo_layout.addWidget(combo_label)
        combo_layout.addWidget(self.quality_combo, stretch=1)

        layout.addWidget(title_label)
        layout.addLayout(combo_layout)

        self.reset_display()

    def reset_display(self):
        """Reset dropdown to default placeholder state."""
        self.quality_combo.blockSignals(True)
        self.quality_combo.clear()
        self.quality_combo.addItem("-- Analyze URL to load available formats --", userData=None)
        self.quality_combo.setEnabled(False)
        self.quality_combo.blockSignals(False)
        self.format_cleared.emit()

    def populate_formats(self, video_formats: List[Dict[str, Any]], audio_formats: List[Dict[str, Any]]):
        """Populate combo box with grouped Video and Audio formats."""
        self.quality_combo.blockSignals(True)
        self.quality_combo.clear()

        # Default placeholder item (index 0)
        self.quality_combo.addItem("-- Select a Format --", userData=None)

        # 1. Add Video Formats Group
        if video_formats:
            self.quality_combo.addItem("── VIDEO FORMATS ──", userData=None)
            video_header_idx = self.quality_combo.count() - 1
            self.quality_combo.setItemData(video_header_idx, 0, 33)

            for fmt in video_formats:
                formatted_label = f"🎬 {fmt['label']}"
                self.quality_combo.addItem(formatted_label, userData=fmt)

        # 2. Add Audio Formats Group
        if audio_formats:
            self.quality_combo.addItem("── AUDIO ONLY FORMATS ──", userData=None)
            audio_header_idx = self.quality_combo.count() - 1
            self.quality_combo.setItemData(audio_header_idx, 0, 33)

            for fmt in audio_formats:
                formatted_label = f"🎵 {fmt['label']}"
                self.quality_combo.addItem(formatted_label, userData=fmt)

        self.quality_combo.setEnabled(True)
        self.quality_combo.setCurrentIndex(0)
        self.quality_combo.blockSignals(False)
        self.format_cleared.emit()

    def get_selected_format(self) -> Any:
        """Return the currently selected format dictionary or None."""
        return self.quality_combo.currentData()

    def _on_selection_changed(self, index: int):
        """Handle format selection change."""
        selected_fmt = self.quality_combo.currentData()
        if selected_fmt and isinstance(selected_fmt, dict):
            self.format_selected.emit(selected_fmt)
        else:
            if index > 0 and (selected_fmt is None):
                self.quality_combo.setCurrentIndex(0)
            self.format_cleared.emit()
