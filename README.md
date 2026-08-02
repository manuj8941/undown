# Universal Downloader (undown)

A modern, high-performance, modular Windows desktop application for downloading videos and audio from YouTube and 1000+ websites. Built with **Python 3.12+**, **PySide6 (Qt 6)**, and **yt-dlp**.

---

## 🌟 Key Features

- **🎨 Modern 2-Column Dashboard**: Sleek 4-step workflow layout with balanced grid, vibrant card containers, and dynamic Light/Dark theme switching.
- **🌙 Native Windows Dark Titlebar**: Dynamic integration with Windows DWM API (`DwmSetWindowAttribute`) to sync native OS window title bar with Light/Dark themes.
- **🕒 Interactive Download History**: Built-in history list in resizable sidebar with 1-click direct file playback, text truncation (`...`), tooltips, and a 1-click `🗑️ Clear` button.
- **⚡ Asynchronous & Non-Blocking**: High-performance metadata extraction and media downloading powered by `QThread` workers to keep the UI responsive at all times.
- **🎬 FFmpeg Video & Audio Merging**: Automatic high-quality DASH video and audio stream merging with auto-configured FFmpeg binaries.
- **🤖 Automated Anti-Bot Client Fallbacks**: Automatically cycles through YouTube player clients (`web`, `mweb`, `android`, `ios`, `tv`, `web_embedded`) in the background to bypass rate restrictions silently.
- **📁 Portable AppData Persistence**: Stores `config.json` and `history.json` safely in `%LOCALAPPDATA%\UniversalDownloader\` for EXE compilation compatibility.
- **📐 Resizable Sidebar**: Drag and adjust sidebar width dynamically with `QSplitter`.

---

## 🏗️ Project Structure

```text
undown/
├── src/
│   └── universal_downloader/
│       ├── __init__.py                # Package version definition
│       ├── main.py                    # Entry point & QApplication launcher
│       ├── config_manager.py          # AppData configuration persistence (config.json)
│       ├── history_manager.py         # Download history manager (history.json)
│       ├── extractor.py               # yt-dlp metadata extraction & binary setup
│       ├── workers.py                 # Asynchronous QThread workers (AnalysisWorker & DownloadWorker)
│       ├── bin/                       # Portable binaries (ffmpeg.exe, quickjs.exe)
│       └── ui/
│           ├── main_window.py         # Main Window container with QSplitter & DWM titlebar
│           ├── styles.py              # Light QSS & Dark QSS design tokens
│           └── components/            # Isolated UI card components
│               ├── url_section.py     # Step 1: URL input & Analyze button
│               ├── info_section.py    # Step 2: Thumbnail & Video metadata preview
│               ├── quality_section.py # Step 3: Video/Audio format selection tabs & dropdown
│               ├── output_section.py  # Step 4: Output folder picker, disk space, & Download trigger
│               ├── status_section.py  # Progress bar, speed/ETA indicators, & status label
│               └── about_dialog.py    # About modal & Developer contact dialog
├── pyproject.toml                     # Python package metadata & build configuration
├── requirements.txt                   # Dependency list (PySide6, yt-dlp, imageio-ffmpeg)
└── README.md                          # Documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Windows 10 / 11
- Python 3.12+

### Running Locally

1. **Activate Virtual Environment** (in PowerShell):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. **Run the Application**:
   ```powershell
   python -m universal_downloader.main
   ```
   *Or using explicit virtualenv python:*
   ```powershell
   .\venv\Scripts\python.exe -m universal_downloader.main
   ```

---

## 👤 Developer & Contact

- **Developer**: Manuj
- **Email**: [manuj8941@gmail.com](mailto:manuj8941@gmail.com)
- **GitHub Repository**: [https://github.com/manuj8941/undown](https://github.com/manuj8941/undown)

> *"I enjoy building software that solves problems without creating new ones."* — **Manuj**

---

## 📄 License
This project is open source and available under the MIT License.
