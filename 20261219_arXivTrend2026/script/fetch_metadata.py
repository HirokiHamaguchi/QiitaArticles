"""Acquire both categories; run manually when downloads are needed."""

from pathlib import Path
import sys

# Allow running this file directly without installing the project as a package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.metadata import fetch_all


# True refetches every month, including months whose paper counts have not changed.
FORCE_REFRESH = False


if __name__ == "__main__":
    fetch_all(force=FORCE_REFRESH)
