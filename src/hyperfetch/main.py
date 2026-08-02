"""
Main Entry Point for HyperFetch Application.
Initializes QApplication, configures global settings, and presents MainWindow.
"""

import sys
import ctypes
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

def setup_windows_app_id():
    """Set explicit AppUserModelID so Windows taskbar displays custom app icon instead of Python Snake."""
    if sys.platform == "win32":
        try:
            app_id = "manuj.hyperfetch.1.0"
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
        except Exception as e:
            print(f"Notice: Could not set AppUserModelID: {e}")

def main():
    """Launch the HyperFetch application shell."""
    setup_windows_app_id()

    # Enable High DPI scaling for crisp display rendering
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("HyperFetch")
    app.setOrganizationName("HyperFetch")

    # Import MainWindow dynamically after QApplication initialization
    from hyperfetch.ui.main_window import MainWindow

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
