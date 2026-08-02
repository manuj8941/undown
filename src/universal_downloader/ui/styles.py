"""
Styles and modern Light/Dark Theme design tokens for Universal Downloader.
Provides ultra-sleek, premium Light and Dark Dashboard QSS stylesheets for PySide6.
"""

LIGHT_THEME_QSS = """
/* Main Window & Central Canvas */
QMainWindow {
    background-color: #F8FAFC;
}

QScrollArea {
    background-color: #F8FAFC;
    border: none;
}

QWidget {
    font-family: 'Segoe UI Variable Text', 'Segoe UI', system-ui, -apple-system, sans-serif;
    font-size: 13px;
    color: #1E293B;
}

/* Left Sidebar Frame */
QFrame#SidebarFrame {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

/* App Header Title */
QLabel#AppLogoTitle {
    font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif;
    font-size: 16px;
    font-weight: 800;
    color: #0F172A;
}

/* Sidebar Navigation Items */
QPushButton#NavTabActive {
    background-color: #EEF2FF;
    color: #4F46E5;
    font-weight: 700;
    text-align: left;
    padding: 10px 16px;
    border: none;
    border-radius: 10px;
}

QPushButton#NavTab {
    background-color: transparent;
    color: #64748B;
    font-weight: 600;
    text-align: left;
    padding: 10px 16px;
    border: none;
    border-radius: 10px;
}

QPushButton#NavTab:hover {
    background-color: #F1F5F9;
    color: #1E293B;
}

/* Sidebar Promo Card */
QFrame#PromoCard {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
}

QLabel#PromoTitle {
    font-weight: 800;
    font-size: 13.5px;
    color: #0F172A;
}

QLabel#PromoSubtitle {
    font-size: 11.5px;
    color: #64748B;
}

QLabel#VersionBadge {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    color: #64748B;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 10px;
}

/* Card Containers */
QFrame#CardFrame {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
}

QFrame#InnerBox {
    background-color: #F8FAFC;
    border: 1px solid #F1F5F9;
    border-radius: 12px;
}

/* Step Badge Number Circle */
QLabel#StepBadge {
    background-color: #4F46E5;
    color: #FFFFFF;
    font-size: 12px;
    font-weight: 800;
    border-radius: 11px;
    min-width: 22px;
    max-width: 22px;
    min-height: 22px;
    max-height: 22px;
}

/* Section Title Labels */
QLabel#SectionTitle {
    font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif;
    font-size: 14.5px;
    font-weight: 700;
    color: #0F172A;
}

/* Input Fields */
QLineEdit {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 10px 14px;
    color: #0F172A;
    font-size: 13px;
    selection-background-color: #4F46E5;
    selection-color: #FFFFFF;
}

QLineEdit:hover {
    border: 1px solid #CBD5E1;
}

QLineEdit:focus {
    border: 1.5px solid #4F46E5;
    background-color: #FFFFFF;
}

QLineEdit:disabled {
    background-color: #F8FAFC;
    color: #94A3B8;
    border: 1px solid #E2E8F0;
}

/* Analyze Button */
QPushButton#AnalyzeButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6366F1, stop:1 #8B5CF6);
    color: #FFFFFF;
    font-weight: 700;
    font-size: 13px;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
}

QPushButton#AnalyzeButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4F46E5, stop:1 #7C3AED);
}

QPushButton#AnalyzeButton:pressed {
    background: #4338CA;
}

QPushButton#AnalyzeButton:disabled {
    background: #CBD5E1;
    color: #FFFFFF;
}

/* Secondary Button (Browse / Action) */
QPushButton#SecondaryButton {
    background-color: #FFFFFF;
    color: #334155;
    font-weight: 600;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 9px 16px;
}

QPushButton#SecondaryButton:hover {
    background-color: #F8FAFC;
    border: 1px solid #CBD5E1;
    color: #0F172A;
}

QPushButton#SecondaryButton:pressed {
    background-color: #F1F5F9;
}

/* Main Gradient Download Button */
QPushButton#DownloadButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #F43F5E, stop:0.5 #8B5CF6, stop:1 #4F46E5);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
    letter-spacing: 0.3px;
}

QPushButton#DownloadButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #E11D48, stop:0.5 #7C3AED, stop:1 #4338CA);
}

QPushButton#DownloadButton:pressed {
    background: #3730A3;
}

QPushButton#DownloadButton:disabled {
    background: #E2E8F0;
    color: #94A3B8;
}

/* Cancel Button State */
QPushButton#CancelButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #EF4444, stop:1 #DC2626);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
}

QPushButton#CancelButton:hover {
    background: #B91C1C;
}

/* ComboBox Dropdown */
QComboBox {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 9px 14px;
    color: #0F172A;
    font-size: 13px;
}

QComboBox:hover {
    border: 1px solid #CBD5E1;
}

QComboBox:focus {
    border: 1.5px solid #4F46E5;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 6px;
    selection-background-color: #EEF2FF;
    selection-color: #4F46E5;
}

/* Format Tab Toggle Buttons */
QPushButton#FormatTabActive {
    background-color: #EEF2FF;
    color: #4F46E5;
    font-weight: 700;
    border: none;
    border-radius: 8px;
    padding: 7px 18px;
}

QPushButton#FormatTab {
    background-color: transparent;
    color: #64748B;
    font-weight: 600;
    border: none;
    border-radius: 8px;
    padding: 7px 18px;
}

QPushButton#FormatTab:hover {
    background-color: #F1F5F9;
    color: #1E293B;
}

/* Security Notice Box */
QFrame#SecurityCard {
    background-color: #F8FAFC;
    border: 1px solid #F1F5F9;
    border-radius: 12px;
}

/* Progress Bar */
QProgressBar {
    background-color: #F1F5F9;
    border: none;
    border-radius: 6px;
    height: 10px;
    text-align: right;
}

QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4F46E5, stop:1 #8B5CF6);
    border-radius: 6px;
}

/* Status Label */
QLabel#StatusLabel {
    color: #4F46E5;
    font-weight: 700;
    font-size: 13px;
}

/* Menu Styling */
QMenu {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 6px;
}

QMenu::item {
    padding: 8px 16px;
    border-radius: 6px;
    color: #1E293B;
    font-size: 13px;
    font-weight: 500;
}

QMenu::item:selected {
    background-color: #EEF2FF;
    color: #4F46E5;
    font-weight: 600;
}
"""


DARK_THEME_QSS = """
/* Main Window & Central Canvas */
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

/* Left Sidebar Frame */
QFrame#SidebarFrame {
    background-color: #111827;
    border-right: 1px solid #1F2937;
}

/* App Header Title */
QLabel#AppLogoTitle {
    font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif;
    font-size: 16px;
    font-weight: 800;
    color: #F8FAFC;
}

/* Sidebar Navigation Items */
QPushButton#NavTabActive {
    background-color: #1E1B4B;
    color: #818CF8;
    font-weight: 700;
    text-align: left;
    padding: 10px 16px;
    border: none;
    border-radius: 10px;
}

QPushButton#NavTab {
    background-color: transparent;
    color: #94A3B8;
    font-weight: 600;
    text-align: left;
    padding: 10px 16px;
    border: none;
    border-radius: 10px;
}

QPushButton#NavTab:hover {
    background-color: #1F2937;
    color: #F8FAFC;
}

/* Sidebar Promo Card */
QFrame#PromoCard {
    background-color: #1F2937;
    border: 1px solid #374151;
    border-radius: 14px;
}

QLabel#PromoTitle {
    font-weight: 800;
    font-size: 13.5px;
    color: #F8FAFC;
}

QLabel#PromoSubtitle {
    font-size: 11.5px;
    color: #94A3B8;
}

QLabel#VersionBadge {
    background-color: #111827;
    border: 1px solid #374151;
    border-radius: 12px;
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 10px;
}

/* Card Containers */
QFrame#CardFrame {
    background-color: #151D2A;
    border: 1px solid #232F45;
    border-radius: 16px;
}

QFrame#InnerBox {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 12px;
}

/* Step Badge Number Circle */
QLabel#StepBadge {
    background-color: #6366F1;
    color: #FFFFFF;
    font-size: 12px;
    font-weight: 800;
    border-radius: 11px;
    min-width: 22px;
    max-width: 22px;
    min-height: 22px;
    max-height: 22px;
}

/* Section Title Labels */
QLabel#SectionTitle {
    font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif;
    font-size: 14.5px;
    font-weight: 700;
    color: #38BDF8;
}

/* Input Fields */
QLineEdit {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 10px;
    padding: 10px 14px;
    color: #F8FAFC;
    font-size: 13px;
    selection-background-color: #6366F1;
    selection-color: #FFFFFF;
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

/* Analyze Button */
QPushButton#AnalyzeButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6366F1, stop:1 #8B5CF6);
    color: #FFFFFF;
    font-weight: 700;
    font-size: 13px;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
}

QPushButton#AnalyzeButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4F46E5, stop:1 #7C3AED);
}

QPushButton#AnalyzeButton:disabled {
    background: #1E293B;
    color: #64748B;
}

/* Secondary Button */
QPushButton#SecondaryButton {
    background-color: #1E293B;
    color: #F8FAFC;
    font-weight: 600;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 9px 16px;
}

QPushButton#SecondaryButton:hover {
    background-color: #334155;
    border: 1px solid #475569;
}

/* Main Gradient Download Button */
QPushButton#DownloadButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #F43F5E, stop:0.5 #8B5CF6, stop:1 #6366F1);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
}

QPushButton#DownloadButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #E11D48, stop:0.5 #7C3AED, stop:1 #4F46E5);
}

QPushButton#DownloadButton:disabled {
    background: #151D2A;
    border: 1px solid #232F45;
    color: #475569;
}

/* Cancel Button State */
QPushButton#CancelButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #EF4444, stop:1 #DC2626);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
}

/* ComboBox Dropdown */
QComboBox {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 10px;
    padding: 9px 14px;
    color: #F8FAFC;
    font-size: 13px;
}

QComboBox QAbstractItemView {
    background-color: #0F172A;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 6px;
    selection-background-color: #1E1B4B;
    selection-color: #818CF8;
}

/* Format Tab Toggle Buttons */
QPushButton#FormatTabActive {
    background-color: #1E1B4B;
    color: #818CF8;
    font-weight: 700;
    border: none;
    border-radius: 8px;
    padding: 7px 18px;
}

QPushButton#FormatTab {
    background-color: transparent;
    color: #94A3B8;
    font-weight: 600;
    border: none;
    border-radius: 8px;
    padding: 7px 18px;
}

QPushButton#FormatTab:hover {
    background-color: #1F2937;
    color: #F8FAFC;
}

/* Security Notice Box */
QFrame#SecurityCard {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 12px;
}

/* Progress Bar */
QProgressBar {
    background-color: #0F172A;
    border: 1px solid #232F45;
    border-radius: 6px;
    height: 10px;
}

QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6366F1, stop:1 #38BDF8);
    border-radius: 6px;
}

/* Status Label */
QLabel#StatusLabel {
    color: #38BDF8;
    font-weight: 700;
    font-size: 13px;
}

/* Menu Styling */
QMenu {
    background-color: #0F172A;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 6px;
}

QMenu::item {
    padding: 8px 16px;
    border-radius: 6px;
    color: #F8FAFC;
    font-size: 13px;
    font-weight: 500;
}

QMenu::item:selected {
    background-color: #1E1B4B;
    color: #818CF8;
    font-weight: 600;
}
"""
