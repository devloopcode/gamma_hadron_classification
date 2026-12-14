from pathlib import Path

ROOT = Path(__file__).resolve().parent


DATA_DIR = ROOT / "data"

RAW_CSV = DATA_DIR / "magic04.data"


TARGET_COL = "class"

FEATURES = [
    "fLength", "fWidth", "fSize", "fConc", "fConc1",
    "fAsym", "fM3Long", "fM3Trans", "fAlpha", "class"
]

COLUMNS = FEATURES + [TARGET_COL]