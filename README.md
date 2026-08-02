# Universal Downloader

A modern, clean, modular Windows desktop application for downloading media files built with Python 3.12+ and PySide6 (Qt 6).

---

## 🏗️ 1. Project Structure

```text
universal-downloader/
├── src/
│   └── universal_downloader/
│       ├── __init__.py                # Package initialization and version definition
│       ├── main.py                    # Entry point (QApplication & Window launcher)
│       └── ui/
│           ├── __init__.py
│           ├── main_window.py         # Main Window container (1000x700 QMainWindow)
│           ├── styles.py              # Dark QSS theme & design tokens
│           └── components/            # Modular UI component widgets
│               ├── __init__.py
│               ├── url_section.py     # URL input textbox & Analyze button
│               ├── info_section.py    # Thumbnail & Video metadata placeholders
│               ├── quality_section.py # Quality & Format dropdown placeholder
│               ├── output_section.py  # Output path, Browse button, & Download button (disabled)
│               └── status_section.py  # Progress bar (0%) & Status label ("Ready")
├── pyproject.toml                     # Modern Python project metadata & build setup
├── requirements.txt                   # Dependency declaration (PySide6)
└── README.md                          # Documentation and roadmap
```

---

## 🎨 2. GUI Framework Choice: PySide6 (Qt 6 for Python)

**PySide6** was selected for Universal Downloader for the following key architectural advantages:

1. **Native Desktop Windows Look & Feel**: PySide6 uses Qt 6's native rendering engine for high-DPI Windows displays, native window chrome, and fast widget layout rendering.
2. **Modular Architecture**: Qt's component layout system (`QVBoxLayout`, `QHBoxLayout`, `QFrame`) allows isolated UI sections to be updated independently without window redesigns.
3. **No Web/Electron Overhead**: Runs directly as a lightweight native C++/Python process with minimal memory footprint and zero browser runtime overhead.
4. **Nuitka Binary Compilation**: PySide6 has first-class Nuitka compilation support via Nuitka's built-in `--enable-plugin=pyside6` plugin, enabling compilation into standalone, portable Windows EXEs.

---

## 🚀 3. How to Run the Application

### Prerequisites
- Windows OS
- Python 3.12 or newer

### Quick Start (Virtual Environment)

1. **Activate the Virtual Environment** (in PowerShell):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. **Run the Application Shell**:
   ```powershell
   python -m universal_downloader.main
   ```
   *Alternatively, using explicit virtualenv interpreter:*
   ```powershell
   .\venv\Scripts\python.exe -m universal_downloader.main
   ```

3. **Install Package in Editable Mode** (Optional):
   ```powershell
   pip install -e .
   universal-downloader
   ```

---

## 🎯 4. Phase 2 Roadmap & Next Steps

In **Phase 2**, the core media extraction engine and metadata parsing will be integrated into the application shell:

1. **yt-dlp Core Integration**:
   - Integration of `yt-dlp` backend module as an asynchronous background worker (using Qt `QThread` / `QRunnable` to prevent UI freezing).
2. **URL Analysis & Metadata Extraction**:
   - Enable the **Analyze** button to fetch real video metadata upon entering a URL.
   - Populating video title, duration, author, and fetching cover thumbnail images into the `InfoSection`.
3. **Format & Quality Resolution**:
   - Populating the `QualitySection` dropdown with actual available formats (e.g. 1080p, 720p, MP3 Audio, etc.).
4. **Interactive UI State Updates**:
   - Dynamically enable the **Download** button once valid URL metadata is extracted.
