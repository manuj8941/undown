"""
Styles and modern dark design tokens for Universal Downloader.
Provides an ultra-clean, modern Fluent Dark QSS stylesheet for PySide6.
"""

DARK_THEME_QSS = """
/* Main Window & Central Container */
QMainWindow {
    background-color: #0B0F19;
}

QScrollArea {
    background-color: #0B0F19;
    border: none;
}

QWidget {
    font-family: 'Segoe UI Variable Text', 'Segoe UI', system-ui, -apple-system, sans-serif;
    font-size: 13px;
    color: #F1F5F9;
}

/* Card Containers */
QFrame#CardFrame {
    background-color: #151D2A;
    border: 1px solid #232F45;
    border-radius: 12px;
}

QFrame#PlaceholderBox {
    background-color: #0F172A;
    border: 1px dashed #334155;
    border-radius: 10px;
}

/* Section Titles */
QLabel#SectionTitle {
    font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif;
    font-size: 14px;
    font-weight: 700;
    color: #38BDF8;
    letter-spacing: 0.3px;
}

QLabel#PlaceholderText {
    color: #94A3B8;
    font-size: 13px;
}

/* Text Line Edits */
QLineEdit {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 8px;
    padding: 9px 14px;
    color: #F8FAFC;
    font-size: 13px;
    selection-background-color: #0284C7;
}

QLineEdit:hover {
    border: 1px solid #3B82F6;
}

QLineEdit:focus {
    border: 1.5px solid #38BDF8;
    background-color: #0B132B;
}

QLineEdit:disabled {
    background-color: #1E293B;
    color: #64748B;
    border: 1px solid #1E293B;
}

/* Buttons */
QPushButton {
    background-color: #0284C7;
    color: #FFFFFF;
    font-weight: 600;
    border: none;
    border-radius: 8px;
    padding: 9px 18px;
    min-height: 22px;
}

QPushButton:hover {
    background-color: #0369A1;
}

QPushButton:pressed {
    background-color: #075985;
}

QPushButton:disabled {
    background-color: #1E293B;
    color: #475569;
    border: 1px solid #334155;
}

/* Secondary Button (Analyze / Browse) */
QPushButton#SecondaryButton {
    background-color: #1E293B;
    color: #F8FAFC;
    border: 1px solid #334155;
}

QPushButton#SecondaryButton:hover {
    background-color: #334155;
    border: 1px solid #475569;
}

QPushButton#SecondaryButton:pressed {
    background-color: #0F172A;
}

/* Analyze Button Specific */
QPushButton#AnalyzeButton {
    background-color: #0284C7;
    color: #FFFFFF;
    font-weight: 600;
    border: none;
    border-radius: 8px;
}

QPushButton#AnalyzeButton:hover {
    background-color: #0369A1;
}

QPushButton#AnalyzeButton:disabled {
    background-color: #1E293B;
    color: #64748B;
}

/* Primary Download Button */
QPushButton#DownloadButton {
    background-color: #10B981;
    color: #FFFFFF;
    font-size: 14.5px;
    font-weight: 700;
    padding: 12px 24px;
    border-radius: 10px;
    letter-spacing: 0.4px;
}

QPushButton#DownloadButton:hover {
    background-color: #059669;
}

QPushButton#DownloadButton:pressed {
    background-color: #047857;
}

QPushButton#DownloadButton:disabled {
    background-color: #151D2A;
    border: 1px solid #232F45;
    color: #334155;
}

/* Cancel Button State */
QPushButton#CancelButton {
    background-color: #EF4444;
    color: #FFFFFF;
    font-size: 14.5px;
    font-weight: 700;
    padding: 12px 24px;
    border-radius: 10px;
}

QPushButton#CancelButton:hover {
    background-color: #DC2626;
}

QPushButton#CancelButton:pressed {
    background-color: #B91C1C;
}

/* Dropdown ComboBox */
QComboBox {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 8px;
    padding: 8px 14px;
    color: #F8FAFC;
    min-height: 20px;
}

QComboBox:hover {
    border: 1px solid #3B82F6;
}

QComboBox:focus {
    border: 1.5px solid #38BDF8;
}

QComboBox:disabled {
    background-color: #1E293B;
    color: #475569;
    border: 1px solid #1E293B;
}

QComboBox::drop-down {
    border: none;
    padding-right: 12px;
}

QComboBox QAbstractItemView {
    background-color: #0F172A;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 4px;
    selection-background-color: #0284C7;
    selection-color: #FFFFFF;
}

/* Progress Bar */
QProgressBar {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 8px;
    text-align: center;
    color: #F8FAFC;
    font-weight: 600;
    font-size: 12px;
    height: 20px;
}

QProgressBar::chunk {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0284C7, stop:1 #38BDF8);
    border-radius: 7px;
}

/* Status Label */
QLabel#StatusLabel {
    color: #38BDF8;
    font-weight: 600;
    font-size: 13px;
}
"""
