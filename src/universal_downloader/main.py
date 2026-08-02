"""
Main Entry Point for Universal Downloader Application.
"""

import os
import sys
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication


def _setup_environment():
    """Ensure bundled bin directory (with QuickJS) is registered in PATH."""
    package_dir = Path(__file__).parent
    bin_dir = str((package_dir / "bin").resolve())
    if bin_dir not in os.environ.get("PATH", ""):
        os.environ["PATH"] = bin_dir + os.pathsep + os.environ.get("PATH", "")


def main():
    """Launch the Universal Downloader application shell."""
    _setup_environment()

    # Ensure high DPI scaling and crisp text rendering on Windows
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("Universal Downloader")
    app.setOrganizationName("UniversalDownloader")

    from universal_downloader.ui.main_window import MainWindow
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
