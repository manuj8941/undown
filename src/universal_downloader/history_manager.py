"""
History Manager Module for Universal Downloader.
Manages persistent download history storage in history.json.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List

HISTORY_FILE = Path(__file__).parent / "history.json"


def load_history() -> List[Dict[str, Any]]:
    """Load download history list from history.json."""
    if not HISTORY_FILE.exists():
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except Exception as e:
        print(f"Warning: Could not load history.json: {e}")
    return []


def save_history(history_list: List[Dict[str, Any]]) -> bool:
    """Save download history list to history.json."""
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history_list, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Warning: Could not save history.json: {e}")
        return False


def add_history_item(title: str, file_path: str, format_str: str = "") -> List[Dict[str, Any]]:
    """Add a new completed download entry to history."""
    history = load_history()

    item = {
        "title": title,
        "file_path": file_path,
        "format": format_str,
    }

    # Filter out duplicate paths if existing
    history = [h for h in history if h.get("file_path") != file_path]
    history.insert(0, item)  # Newest first

    # Limit history to 50 items max
    history = history[:50]
    save_history(history)
    return history


def clear_history() -> bool:
    """Clear all download history entries."""
    return save_history([])
