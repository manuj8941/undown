"""
Media Info Section Component.
Step 2: Video information card with circular step badge, thumbnail preview, title, uploader, and duration.
"""

from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QFont, QImage, QPainter, QPainterPath, QPixmap
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


def create_rounded_pixmap(pixmap: QPixmap, width: int, height: int, radius: int = 10) -> QPixmap:
    """Scale a QPixmap smoothly and apply rounded corners mask."""
    if pixmap.isNull():
        return pixmap

    scaled = pixmap.scaled(
        width, height,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )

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

    # Draw subtle play overlay circle icon
    center_x, center_y = width // 2, height // 2
    painter.setBrush(QColor(0, 0, 0, 140))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawEllipse(center_x - 20, center_y - 20, 40, 40)

    # Play triangle
    triangle = QPainterPath()
    triangle.moveTo(center_x - 5, center_y - 9)
    triangle.lineTo(center_x + 9, center_y)
    triangle.lineTo(center_x - 5, center_y + 9)
    triangle.closeSubpath()
    painter.setBrush(QColor(255, 255, 255, 240))
    painter.drawPath(triangle)

    painter.end()

    return target


class InfoSection(QFrame):
    """Step 2 Card Component displaying video information and thumbnail preview."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardFrame")
        self._init_ui()

    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(18, 14, 18, 14)
        main_layout.setSpacing(10)

        # Header with circular step badge (2)
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        badge = QLabel("2")
        badge.setObjectName("StepBadge")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_label = QLabel("Video information")
        title_label.setObjectName("SectionTitle")

        header_layout.addWidget(badge)
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        content_layout = QHBoxLayout()
        content_layout.setSpacing(16)

        # Thumbnail Container (~16:9 ratio, compact 260x146)
        self.thumbnail_frame = QFrame()
        self.thumbnail_frame.setObjectName("InnerBox")
        self.thumbnail_frame.setFixedSize(260, 146)

        thumb_layout = QVBoxLayout(self.thumbnail_frame)
        thumb_layout.setContentsMargins(0, 0, 0, 0)
        self.thumbnail_placeholder_label = QLabel("Thumbnail Placeholder")
        self.thumbnail_placeholder_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.thumbnail_placeholder_label.setStyleSheet("color: #94A3B8; font-weight: 500;")
        self.thumbnail_placeholder_label.setWordWrap(True)
        thumb_layout.addWidget(self.thumbnail_placeholder_label)

        # Details Container
        self.info_frame = QFrame()
        self.info_frame.setObjectName("InnerBox")

        info_layout = QVBoxLayout(self.info_frame)
        info_layout.setContentsMargins(18, 14, 18, 14)
        info_layout.setSpacing(8)

        self.info_placeholder_label = QLabel()
        self.info_placeholder_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.info_placeholder_label.setWordWrap(True)

        info_layout.addWidget(self.info_placeholder_label)

        content_layout.addWidget(self.thumbnail_frame)
        content_layout.addWidget(self.info_frame, stretch=1)

        main_layout.addLayout(header_layout)
        main_layout.addLayout(content_layout)

        self.reset_display()

    def reset_display(self):
        """Reset component to default placeholder state."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("🖼️\nThumbnail Preview")
        self.info_placeholder_label.setText(
            "<span style='color: #64748B; font-size: 13.5px; font-weight: 600;'>"
            "Media Details Placeholder</span><br><br>"
            "<span style='color: #94A3B8; font-size: 12.5px;'>"
            "• <b>Title:</b> -<br>"
            "• <b>Uploader:</b> -<br>"
            "• <b>Duration:</b> -"
            "</span>"
        )

    def show_loading(self):
        """Set UI state to loading/analyzing."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("⏳\nFetching Thumbnail...")
        self.info_placeholder_label.setText(
            "<span style='color: #4F46E5; font-size: 14px; font-weight: 700;'>"
            "⏳ Analyzing URL...</span><br><br>"
            "<span style='color: #64748B; font-size: 12.5px;'>Extracting title, duration, author, and available formats...</span>"
        )

    def display_metadata(self, metadata: dict, raw_pixmap: QPixmap = None):
        """Display extracted video title, uploader, duration, and thumbnail preview."""
        title = metadata.get("title", "Unknown Title").strip()
        uploader = metadata.get("uploader", "Unknown Uploader").strip()
        duration = metadata.get("duration", "Unknown").strip()

        formatted_info = (
            f"<div style='line-height: 1.35; margin-bottom: 8px;'>"
            f"<span style='font-size: 15.5px; font-weight: 800; color: #0F172A;'>{title}</span>"
            f"</div>"
            f"<div style='margin-top: 8px; font-size: 12.5px; color: #475569;'>"
            f"👤 <span style='color: #64748B;'>Uploader:</span> <b style='color: #4F46E5;'>{uploader}</b><br>"
            f"⏱️ <span style='color: #64748B;'>Duration:</span> <b style='color: #1E293B;'>{duration}</b>"
            f"</div>"
        )
        self.info_placeholder_label.setText(formatted_info)

        if raw_pixmap and not raw_pixmap.isNull():
            rounded = create_rounded_pixmap(raw_pixmap, 260, 146, radius=10)
            self.thumbnail_placeholder_label.setPixmap(rounded)
            self.thumbnail_placeholder_label.setText("")
        else:
            self.thumbnail_placeholder_label.setPixmap(QPixmap())
            self.thumbnail_placeholder_label.setText("🖼️\nNo Thumbnail Available")

    def show_error(self, error_message: str):
        """Display error message."""
        self.thumbnail_placeholder_label.setPixmap(QPixmap())
        self.thumbnail_placeholder_label.setText("⚠️\nAnalysis Error")
        formatted_error = (
            f"<div style='margin-bottom: 6px;'>"
            f"<span style='color: #EF4444; font-size: 14px; font-weight: 800;'>⚠️ Analysis Failed</span>"
            f"</div>"
            f"<div style='color: #DC2626; font-size: 12px; line-height: 1.35;'>{error_message}</div>"
        )
        self.info_placeholder_label.setText(formatted_error)
