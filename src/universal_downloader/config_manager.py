"""
Configuration Manager for Universal Downloader.
Handles loading and persisting app configuration to AppData Local directory.
"""

import json
import os
from pathlib import Path


def get_app_data_dir() -> Path:
    """Return user AppData Local directory for UniversalDownloader."""
    local_appdata = os.environ.get("LOCALAPPDATA")
    if local_appdata:
        app_dir = Path(local_appdata) / "UniversalDownloader"
    else:
        app_dir = Path.home() / ".undown"

    app_dir.mkdir(parents=True, exist_ok=True)
    return app_dir


CONFIG_FILE_PATH = get_app_data_dir() / "config.json"


def get_default_output_folder() -> str:
    """Return default output folder (user's Downloads directory)."""
    downloads_path = Path.home() / "Downloads"
    return str(downloads_path if downloads_path.exists() else Path.home())


def load_config() -> dict:
    """Load configuration from config.json. Returns default dict if missing/invalid."""
    # Check AppData path first, fallback to current dir
    target_path = CONFIG_FILE_PATH
    if not target_path.exists() and Path("config.json").exists():
        target_path = Path("config.json")

    if not target_path.exists():
        return {}

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    except Exception as e:
        print(f"Warning: Failed to read {target_path}: {e}")

    return {}


def save_config(config_data: dict) -> bool:
    """Save configuration dictionary to config.json in AppData."""
    try:
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(config_data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error: Failed to write {CONFIG_FILE_PATH}: {e}")
        return False


def get_output_folder() -> str:
    """Retrieve saved output folder from config, falling back to default."""
    config = load_config()
    saved_folder = config.get("output_folder")
    if saved_folder and isinstance(saved_folder, str) and os.path.isdir(saved_folder):
        return saved_folder
    return get_default_output_folder()


def set_output_folder(folder_path: str) -> bool:
    """Persist updated output folder path to config.json."""
    config = load_config()
    config["output_folder"] = folder_path
    return save_config(config)
