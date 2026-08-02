"""
YouTube Cookies Manager Modal Dialog Component.
Provides 1-click cookies.txt file import and direct copy-paste cookies text saver.
"""

import os
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)


class CookieDialog(QDialog):
    """Modal Dialog for setting up YouTube account cookies via file import or copy-paste text."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Connect YouTube Session (Cookies)")
        self.setFixedSize(520, 440)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowContextHelpButtonHint)

        if parent:
            self.setStyleSheet(parent.styleSheet())

        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 20)
        layout.setSpacing(14)

        # Header Logo & Title
        header_layout = QHBoxLayout()
        header_layout.setSpacing(14)

        logo = QLabel("🍪")
        logo.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #F59E0B, stop:1 #D97706); "
            "color: #FFFFFF; font-size: 26px; border-radius: 12px; padding: 10px;"
        )

        title_box = QVBoxLayout()
        title_box.setSpacing(2)

        app_name = QLabel("YouTube Cookies Session")
        app_name.setStyleSheet("font-size: 17px; font-weight: 800;")

        sub_label = QLabel("Bypass bot challenges & download age-gated videos.")
        sub_label.setStyleSheet("font-size: 12px; color: #64748B; font-weight: 500;")

        title_box.addWidget(app_name)
        title_box.addWidget(sub_label)

        header_layout.addWidget(logo)
        header_layout.addLayout(title_box, stretch=1)

        # Status Box
        self.status_box = QFrame()
        self.status_box.setObjectName("InnerBox")

        box_layout = QHBoxLayout(self.status_box)
        box_layout.setContentsMargins(14, 10, 14, 10)

        self.cookie_status_label = QLabel()
        self._update_cookie_status()

        box_layout.addWidget(self.cookie_status_label)

        # 1-Click File Import Row
        file_row = QHBoxLayout()
        file_row.setSpacing(10)

        import_file_btn = QPushButton("📂  Import cookies.txt File...")
        import_file_btn.setObjectName("SecondaryButton")
        import_file_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        import_file_btn.clicked.connect(self._import_file_action)

        file_row.addWidget(import_file_btn)

        # Paste Cookies Area Title
        paste_label = QLabel("Or paste cookies text content below:")
        paste_label.setStyleSheet("font-weight: 600; font-size: 12.5px; color: #475569;")

        self.cookies_text_edit = QPlainTextEdit()
        self.cookies_text_edit.setPlaceholderText("# Netscape HTTP Cookie File\n# Paste cookies text here...")
        self.cookies_text_edit.setStyleSheet("font-family: Consolas, monospace; font-size: 11.5px;")

        # Bottom Buttons
        button_row = QHBoxLayout()
        button_row.setSpacing(10)

        save_btn = QPushButton("💾 Save Cookies")
        save_btn.setObjectName("AnalyzeButton")
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self._save_text_action)

        clear_btn = QPushButton("🗑️ Remove Saved Cookies")
        clear_btn.setObjectName("SecondaryButton")
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_btn.clicked.connect(self._remove_cookies_action)

        close_btn = QPushButton("Close")
        close_btn.setObjectName("SecondaryButton")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.accept)

        button_row.addWidget(save_btn)
        button_row.addWidget(clear_btn)
        button_row.addWidget(close_btn)

        layout.addLayout(header_layout)
        layout.addWidget(self.status_box)
        layout.addLayout(file_row)
        layout.addWidget(paste_label)
        layout.addWidget(self.cookies_text_edit, stretch=1)
        layout.addLayout(button_row)

    def _update_cookie_status(self):
        """Update cookie status banner based on existing cookies.txt file."""
        target = Path("cookies.txt").resolve()
        if target.exists() and target.stat().st_size > 0:
            size_kb = target.stat().st_size / 1024.0
            self.cookie_status_label.setText(f"🟢 <b>Active Session:</b> <code>cookies.txt</code> loaded ({size_kb:.1f} KB)")
            self.cookie_status_label.setStyleSheet("color: #10B981; font-size: 12.5px;")
        else:
            self.cookie_status_label.setText("⚪ <b>No Cookies Active:</b> Import a file or paste text below.")
            self.cookie_status_label.setStyleSheet("color: #64748B; font-size: 12.5px;")

    def _import_file_action(self):
        """Import cookies.txt file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select cookies.txt File",
            "",
            "Text Files (*.txt);;All Files (*)"
        )
        if file_path and os.path.exists(file_path):
            try:
                import shutil
                target = Path("cookies.txt").resolve()
                shutil.copy2(file_path, target)
                self._update_cookie_status()
            except Exception as e:
                self.cookie_status_label.setText(f"🔴 Error importing file: {e}")
                self.cookie_status_label.setStyleSheet("color: #EF4444; font-size: 12.5px;")

    def _save_text_action(self):
        """Save pasted cookies text to cookies.txt."""
        text = self.cookies_text_edit.toPlainText().strip()
        if not text:
            self.cookie_status_label.setText("⚠️ Please paste cookies text before saving.")
            self.cookie_status_label.setStyleSheet("color: #F59E0B; font-size: 12.5px;")
            return

        try:
            target = Path("cookies.txt").resolve()
            with open(target, "w", encoding="utf-8") as f:
                f.write(text)
            self.cookies_text_edit.clear()
            self._update_cookie_status()
        except Exception as e:
            self.cookie_status_label.setText(f"🔴 Error saving cookies: {e}")
            self.cookie_status_label.setStyleSheet("color: #EF4444; font-size: 12.5px;")

    def _remove_cookies_action(self):
        """Delete saved cookies.txt file."""
        target = Path("cookies.txt").resolve()
        if target.exists():
            try:
                target.unlink()
                self._update_cookie_status()
            except Exception as e:
                print(f"Warning: Could not remove cookies.txt: {e}")
