"""
Styles and modern Light/Dark Theme design tokens for Universal Downloader.
Matches the exact ultra-sleek, dark and light dashboard aesthetics.
"""

LIGHT_THEME_QSS = """
/* Main Window & Central Canvas */
QMainWindow {
    background-color: #F8FAFC;
}

QDialog {
    background-color: #FFFFFF;
    color: #0F172A;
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

/* History List Component */
QListWidget#HistoryList {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 4px;
    outline: none;
}

QListWidget#HistoryList::item {
    background-color: #FFFFFF;
    border: 1px solid #F1F5F9;
    border-radius: 8px;
    padding: 8px 10px;
    margin-bottom: 4px;
    color: #0F172A;
    font-size: 12px;
    font-weight: 500;
}

QListWidget#HistoryList::item:hover {
    background-color: #EEF2FF;
    border: 1px solid #C7D2FE;
    color: #4F46E5;
}

QListWidget#HistoryList::item:selected {
    background-color: #4F46E5;
    color: #FFFFFF;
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

QPushButton#AnalyzeButton:disabled {
    background: #CBD5E1;
    color: #FFFFFF;
}

/* Secondary Button */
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

/* Main Gradient Download Button */
QPushButton#DownloadButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #F43F5E, stop:0.5 #8B5CF6, stop:1 #4F46E5);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
}

QPushButton#DownloadButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #E11D48, stop:0.5 #7C3AED, stop:1 #4338CA);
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

/* ComboBox Dropdown */
QComboBox {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 9px 14px;
    color: #0F172A;
    font-size: 13px;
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
    background-color: #0B0E17;
}

QDialog {
    background-color: #121624;
    color: #F8FAFC;
}

QScrollArea {
    background-color: #0B0E17;
    border: none;
}

QWidget {
    font-family: 'Segoe UI Variable Text', 'Segoe UI', system-ui, -apple-system, sans-serif;
    font-size: 13px;
    color: #F1F5F9;
}

/* Left Sidebar Frame */
QFrame#SidebarFrame {
    background-color: #101422;
    border-right: 1px solid #1E2436;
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
    background-color: #1C193B;
    color: #A5B4FC;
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
    background-color: #1A2035;
    color: #F8FAFC;
}

/* History List Component */
QListWidget#HistoryList {
    background-color: #0B0E17;
    border: 1px solid #1E2436;
    border-radius: 10px;
    padding: 4px;
    outline: none;
}

QListWidget#HistoryList::item {
    background-color: #141929;
    border: 1px solid #1E2436;
    border-radius: 8px;
    padding: 8px 10px;
    margin-bottom: 4px;
    color: #E2E8F0;
    font-size: 12px;
    font-weight: 500;
}

QListWidget#HistoryList::item:hover {
    background-color: #1C193B;
    border: 1px solid #4338CA;
    color: #A5B4FC;
}

QListWidget#HistoryList::item:selected {
    background-color: #4F46E5;
    color: #FFFFFF;
}

/* Sidebar Promo Card */
QFrame#PromoCard {
    background-color: #141929;
    border: 1px solid #1E2436;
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
    background-color: #101422;
    border: 1px solid #1E2436;
    border-radius: 12px;
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 10px;
}

/* Card Containers */
QFrame#CardFrame {
    background-color: #141929;
    border: 1px solid #1E2436;
    border-radius: 16px;
}

QFrame#InnerBox {
    background-color: #0B0E17;
    border: 1px solid #1C2234;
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
    color: #F8FAFC;
}

/* Input Fields */
QLineEdit {
    background-color: #0B0E17;
    border: 1px solid #1E2436;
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
    border: 1.5px solid #6366F1;
    background-color: #080A12;
}

QLineEdit:disabled {
    background-color: #141929;
    color: #64748B;
    border: 1px solid #1E2436;
}

/* Analyze Button */
QPushButton#AnalyzeButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #D946EF, stop:1 #8B5CF6);
    color: #FFFFFF;
    font-weight: 700;
    font-size: 13px;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
}

QPushButton#AnalyzeButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #C026D3, stop:1 #7C3AED);
}

QPushButton#AnalyzeButton:disabled {
    background: #1E2436;
    color: #64748B;
}

/* Secondary Button */
QPushButton#SecondaryButton {
    background-color: #1A2035;
    color: #F8FAFC;
    font-weight: 600;
    border: 1px solid #28324A;
    border-radius: 10px;
    padding: 9px 16px;
}

QPushButton#SecondaryButton:hover {
    background-color: #242D45;
    border: 1px solid #3B486B;
}

/* Main Gradient Download Button */
QPushButton#DownloadButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #EC4899, stop:0.5 #8B5CF6, stop:1 #4F46E5);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 800;
    padding: 13px 24px;
    border: none;
    border-radius: 12px;
}

QPushButton#DownloadButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #DB2777, stop:0.5 #7C3AED, stop:1 #4338CA);
}

QPushButton#DownloadButton:disabled {
    background: #101422;
    border: 1px solid #1E2436;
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
    background-color: #0B0E17;
    border: 1px solid #1E2436;
    border-radius: 10px;
    padding: 9px 14px;
    color: #F8FAFC;
    font-size: 13px;
}

QComboBox QAbstractItemView {
    background-color: #0B0E17;
    border: 1px solid #28324A;
    border-radius: 10px;
    padding: 6px;
    selection-background-color: #1C193B;
    selection-color: #A5B4FC;
}

/* Format Tab Toggle Buttons */
QPushButton#FormatTabActive {
    background-color: #1C193B;
    color: #A5B4FC;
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
    background-color: #1A2035;
    color: #F8FAFC;
}

/* Security Notice Box */
QFrame#SecurityCard {
    background-color: #0B0E17;
    border: 1px solid #1C2234;
    border-radius: 12px;
}

/* Progress Bar */
QProgressBar {
    background-color: #0B0E17;
    border: 1px solid #1E2436;
    border-radius: 6px;
    height: 10px;
}

QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6366F1, stop:1 #A855F7);
    border-radius: 6px;
}

/* Status Label */
QLabel#StatusLabel {
    color: #A5B4FC;
    font-weight: 700;
    font-size: 13px;
}

/* Menu Styling */
QMenu {
    background-color: #141929;
    border: 1px solid #28324A;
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
    background-color: #1C193B;
    color: #A5B4FC;
    font-weight: 600;
}
"""
