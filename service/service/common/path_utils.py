# service/config/path_utils.py
import os
import sys

def _get_base_dir() -> str:
    """Return the directory where this script/executable resides."""
    if getattr(sys, 'frozen', False):  # Running as PyInstaller executable
        return os.path.dirname(sys.executable)
    else:  # Running in normal Python
        return os.path.dirname(os.path.abspath(__file__))

def _resource_path(relative_path: str) -> str:
    """
    Get absolute path to resource, works for dev and PyInstaller bundle.
    """
    if getattr(sys, "frozen", False):  # Running in a PyInstaller bundle
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, "resources", relative_path)

# Global static base directory constant
BASE_DIR: str = _get_base_dir()

RESOURCE_DIR: str = _resource_path("")
