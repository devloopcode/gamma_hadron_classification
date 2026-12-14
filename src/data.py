import pandas as pd
import numpy as np
from src.config import TARGET_COL
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import RandomOverSampler

def scale_datasets(df: pd.DataFrame, over_sample: bool = False) -> tuple[np.ndarray, pd.DataFrame, pd.Series]:
    X = df.drop(columns=TARGET_COL)
    y = df[TARGET_COL]

    scaler = StandardScaler()

    X = scaler.fit_transform(X)

    if over_sample:
        ros = RandomOverSampler()

        X,y = ros.fit_resample(X,y)


    data = np.hstack((X, y.values.reshape(-1, 1)))

    return data, X, y

    