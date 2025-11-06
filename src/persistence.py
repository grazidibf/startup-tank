"""
persistence.py
Handles saving and loading startup data using JSON files.
Simulates a simple database through text storage.
"""

import json
from typing import List, Dict


def save_startup(startup: Dict, file: str = "data/startups.txt") -> None:
    """
    Saves a single startup dictionary to the file as a JSON line.
    Each startup is stored in a separate line for easy reading.
    """
    with open(file, "a", encoding="utf-8") as f:
            json.dump(startup, f)
            f.write("\n")

def load_startups(file: str = "data/startups.txt") -> List[Dict]:
    """Loads all saved startups from the file and returns them as a list."""
    startups: List[Dict] = []

    try:
        with open(file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:  # Ignores empty lines
                    startups.append(json.loads(line))
    except FileNotFoundError:
        pass  # The file doesn’t exist; return empty list
    except json.JSONDecodeError:
        raise RuntimeError("Could not decode startup data — file may be corrupted.")
    except Exception as e:
        raise RuntimeError(f"Unexpected error while loading startups: {e}")
    
    return startups


def overwrite_all_startups(startups: List[Dict], file: str = "data/startups.txt", removed_name=None) -> None:
    """Rewrites the file completely with the current list of startups."""
    try:
        with open(file, "w", encoding="utf-8") as f:
            for s in startups:
                json.dump(s, f)
                f.write("\n")
    except Exception as e:
        raise RuntimeError(f"Failed to update startup records: {e}")


def clear_startups_file(file: str = "data/startups.txt") -> None:
    """Clears the entire file, removing all saved startups."""
    try:
        with open(file, "w", encoding="utf-8"):
            pass
    except Exception as e:
        raise RuntimeError(f"Failed to clear startups file: {e}")