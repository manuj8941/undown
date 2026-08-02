"""
Configuration Manager for Universal Downloader.
Handles loading and persisting app configuration to config.json.
"""

import json
import os
from pathlib import Path

# Default config file path in project root or execution directory
CONFIG_FILE_PATH = Path("config.json")


def get_default_output_folder() -> str:
    """Return default output folder (user's Downloads directory)."""
    downloads_path = Path.home() / "Downloads"
    return str(downloads_path if downloads_path.exists() else Path.home())


def load_config() -> dict:
    """Load configuration from config.json. Returns default dict if missing/invalid."""
    if not CONFIG_FILE_PATH.exists():
        return {}

    try:
        with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    except Exception as e:
        print(f"Warning: Failed to read {CONFIG_FILE_PATH}: {e}")

    return {}


def save_config(config_data: dict) -> bool:
    """Save configuration dictionary to config.json."""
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
