"""
Media Info Section Component.
Displays thumbnail preview with rounded corners and extracted video metadata (title, uploader, duration).
Handles long titles gracefully.
"""

from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QBitmap, QColor, QFont, QImage, QPainter, QPainterPath, QPixmap
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


def create_rounded_pixmap(pixmap: QPixmap, width: int, height: int, radius: int = 8) -> QPixmap:
    """Scale a QPixmap smoothly and apply rounded corners mask."""
    if pixmap.isNull():
        return pixmap

    scaled = pixmap.scaled(
        width, height,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )

    # Crop to exact dimensions
    target = QPixmap(width, height)
    target.fill(Qt.GlobalColor.transparent)

    painter = QPainter(target)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

    path = QPainterPath()
    path.addRoundedRect(QRectF(0, 0, width, height), radius, radius)
    painter.setClipPath(path)

    # Center cropped image
    x = (width - scaled.width()) // 2
    y = (height - scaled.height()) // 2
    painter.drawPixmap(x, y, scaled)
    painter.end()

    return target


class InfoSection(QFrame):
    """Component displaying media thumbnail and video information."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(18, 16, 18, 16)
        main_layout.setSpacing(12)

        # Header Title
        title_label = QLabel("📺 Media Information")
        title_label.setObjectName("SectionTitle")
        main_layout.addWidget(title_label)

        content_layout = QHBoxLayout()
        content_layout.setSpacing(16)

        # Thumbnail Container
        self.thumbnail_frame = QFrame()
        self.thumbnail_frame.setObjectName("PlaceholderBox")
        self.thumbnail_frame.setFixedSize(280, 158)  # ~16:9 ratio

        thumb_layout = QVBoxLayout(self.thumbnail_frame)
        thumb_layout.setContentsMargins(0, 0, 0, 0)
        self.thumbnail_placeholder_label = QLabel("Thumbnail Placeholder")
        self.thumbnail_placeholder_label.setObjectName("PlaceholderText")
        self.thumbnail_placeholder_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.thumbnail_placeholder_label.setWordWrap(True)
        thumb_layout.addWidget(self.thumbnail_placeholder_label)

        # Video Metadata Container
        self.info_frame = QFrame()
        self.info_frame.setObjectName("PlaceholderBox")

        info_layout = QVBoxLayout(self.info_frame)
        info_layout.setContentsMargins(18, 16, 18, 16)
        info_layout.setSpacing(10)

        self.info_placeholder_label = QLabel()
        self.info_placeholder_label.setObjectName("PlaceholderText")
        self.info_placeholder_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.info_placeholder_label.setWordWrap(True)

        info_layout.addWidget(self.info_placeholder_label)

        content_layout.addWidget(self.thumbnail_frame)
        content_layout.addWidget(self.info_frame, stretch=1)

        main_layout.addLayout(content_layout)

        self.reset_display()

    def reset_display(self):
        """Reset component to default placeholder state."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("🖼️\nThumbnail Placeholder")
        self.info_placeholder_label.setText(
            "<span style='color: #64748B; font-size: 13.5px; font-weight: 500;'>"
            "Media Details Placeholder</span><br><br>"
            "<span style='color: #94A3B8;'>"
            "• <b>Title:</b> -<br>"
            "• <b>Channel / Uploader:</b> -<br>"
            "• <b>Duration:</b> -"
            "</span>"
        )

    def show_loading(self):
        """Set UI state to loading/analyzing."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("⏳\nFetching Thumbnail...")
        self.info_placeholder_label.setText(
            "<span style='color: #38BDF8; font-size: 14px; font-weight: 600;'>"
            "⏳ Analyzing URL...</span><br><br>"
            "<span style='color: #94A3B8;'>Extracting title, duration, author, and available stream formats...</span>"
        )

    def display_metadata(self, metadata: dict, raw_pixmap: QPixmap = None):
        """Display extracted video title (handles long titles), uploader, duration, and rounded thumbnail."""
        title = metadata.get("title", "Unknown Title").strip()
        uploader = metadata.get("uploader", "Unknown Uploader").strip()
        duration = metadata.get("duration", "Unknown").strip()

        formatted_info = (
            f"<div style='line-height: 1.35; margin-bottom: 8px;'>"
            f"<span style='font-size: 15px; font-weight: 700; color: #F8FAFC;'>{title}</span>"
            f"</div>"
            f"<div style='margin-top: 10px; font-size: 13px; color: #CBD5E1;'>"
            f"👤 <b>Uploader:</b> <span style='color: #38BDF8;'>{uploader}</span><br>"
            f"⏱️ <b>Duration:</b> <span style='color: #F1F5F9;'>{duration}</span>"
            f"</div>"
        )
        self.info_placeholder_label.setText(formatted_info)

        if raw_pixmap and not raw_pixmap.isNull():
            rounded = create_rounded_pixmap(raw_pixmap, 280, 158, radius=8)
            self.thumbnail_placeholder_label.setPixmap(rounded)
            self.thumbnail_placeholder_label.setText("")
        else:
            self.thumbnail_placeholder_label.setPixmap(QPixmap())
            self.thumbnail_placeholder_label.setText("🖼️\nNo Thumbnail Available")

    def show_error(self, error_message: str):
        """Display user friendly error message without crashing."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("⚠️\nAnalysis Error")
        formatted_error = (
            f"<div style='margin-bottom: 8px;'>"
            f"<span style='color: #EF4444; font-size: 14px; font-weight: 700;'>⚠️ Analysis Failed</span>"
            f"</div>"
            f"<div style='color: #FCA5A5; font-size: 13px; line-height: 1.4;'>{error_message}</div>"
        )
        self.info_placeholder_label.setText(formatted_error)
