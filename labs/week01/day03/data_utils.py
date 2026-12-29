"""Day 3: load a dataset once, then use a saved copy (AEFS 0.9 Ship It)."""
from pathlib import Path

import pandas as pd

CACHE_DIR = Path(__file__).parent / "data"


def load_dataset(path):
    """Read a CSV once and save it as Parquet. Next time, read the saved copy."""
    cached = CACHE_DIR / f"{Path(path).stem}.parquet"
    if cached.exists():
        print("loading the saved copy")
        return pd.read_parquet(cached)

    print("reading the original file")
    df = pd.read_csv(path)
    CACHE_DIR.mkdir(exist_ok=True)
    df.to_parquet(cached)
    return df


def make_splits(df, seed=42):
    """Shuffle, then split into 80% train, 10% validation, 10% test."""
    shuffled = df.sample(frac=1, random_state=seed)
    n = len(df)
    train_end = int(n * 0.8)
    val_end = int(n * 0.9)
    return shuffled[:train_end], shuffled[train_end:val_end], shuffled[val_end:]


if __name__ == "__main__":
    demo = pd.DataFrame({"text": [f"review {i}" for i in range(100)],
                         "label": [i % 2 for i in range(100)]})
    CACHE_DIR.mkdir(exist_ok=True)
    demo.to_csv(CACHE_DIR / "demo.csv", index=False)

    load_dataset(CACHE_DIR / "demo.csv")        # first time
    df = load_dataset(CACHE_DIR / "demo.csv")   # second time

    train, val, test = make_splits(df)
    print(len(train), len(val), len(test))      # 80 10 10