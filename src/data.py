from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "raw" / "creditcard.csv"


def load_data():
    return pd.read_csv(DATA_PATH)


def get_splits(test_size=0.2, random_state=42):
    """Stratified split so train and test keep the same fraud ratio."""
    df = load_data()
    X = df.drop(columns=["Class"])
    y = df["Class"]
    return train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=random_state
    )