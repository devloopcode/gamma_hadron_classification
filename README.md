# magic-gamma-classifier

Classifying gamma-ray vs. hadron (background) events from the [MAGIC Gamma Telescope dataset](https://archive.ics.uci.edu/dataset/159/magic+gamma+telescope) (UCI).

## Dataset

- 19,020 events, 10 numeric features + 1 label
- Classes: `g` = gamma (signal, 12,332), `h` = hadron (background, 6,688)
- Features: `fLength`, `fWidth`, `fSize`, `fConc`, `fConc1`, `fAsym`, `fM3Long`, `fM3Trans`, `fAlpha`, `fDist`

## Project structure

```
.
├── data/
│   └── magic04.data     # raw dataset (CSV, no header)
├── src/
│   ├── config.py        # paths and column names
│   ├── data.py          # scaling and oversampling
│   └── plots.py         # plotting helpers
├── magic04.ipynb        # main notebook
└── requirements.txt
```

## Setup

Requires Python 3.13.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then open `magic04.ipynb` and select the `.venv` kernel.

## Usage

Run the notebook (or any script) from the project root so that `from src import ...` works.

```python
import pandas as pd
from src import config

df = pd.read_csv(config.RAW_CSV, names=config.COLUMNS)
```

## Tools

pandas, NumPy, scikit-learn, imbalanced-learn (class balancing), Optuna (hyperparameter tuning), matplotlib.
