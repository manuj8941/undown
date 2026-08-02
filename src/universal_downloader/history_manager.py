"""
Download History Manager for Universal Downloader.
Manages loading, saving, adding, and clearing history entries in AppData Local directory.
"""

import json
from pathlib import Path
from typing import Any, Dict, List
from universal_downloader.config_manager import get_app_data_dir

HISTORY_FILE_PATH = get_app_data_dir() / "history.json"
MAX_HISTORY_ITEMS = 50


def load_history() -> List[Dict[str, Any]]:
    """Load history list from history.json."""
    target_path = HISTORY_FILE_PATH
    if not target_path.exists() and Path("history.json").exists():
        target_path = Path("history.json")

    if not target_path.exists():
        return []

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except Exception as e:
        print(f"Warning: Could not read history: {e}")

    return []


def save_history(history_data: List[Dict[str, Any]]) -> bool:
    """Save history list to history.json in AppData."""
    try:
        with open(HISTORY_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(history_data[:MAX_HISTORY_ITEMS], f, indent=4)
        return True
    except Exception as e:
        print(f"Error: Could not save history: {e}")
        return False


def add_history_item(title: str, file_path: str, format_str: str) -> None:
    """Add a new entry to the top of download history."""
    if not title or not file_path:
        return

    history = load_history()

    # Deduplicate existing entry for same file_path
    history = [item for item in history if item.get("file_path") != file_path]

    new_item = {
        "title": title,
        "file_path": file_path,
        "format": format_str,
    }

    history.insert(0, new_item)
    save_history(history)


def clear_history() -> bool:
    """Clear all items from download history."""
    return save_history([])
