"""Load the private CLI modules for test discovery."""
import sys
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[1] / "harness-vault" / "09 - System"
sys.path.insert(0, str(SYSTEM))
