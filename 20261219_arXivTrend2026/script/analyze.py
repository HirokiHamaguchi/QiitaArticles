"""Regenerate both categories from saved snapshots."""

from pathlib import Path
import sys

# Allow running this file directly without installing the project as a package.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.analysis import analyze_all


if __name__ == "__main__":
    analyze_all()
