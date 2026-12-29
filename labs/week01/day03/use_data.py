"""Day 3: use load_dataset on a real Kaggle file and time it."""
import time

from data_utils import CACHE_DIR, load_dataset, make_splits

CSV_FILE = CACHE_DIR / "winemag-data-130k-v2.csv"

start = time.perf_counter()
df = load_dataset(CSV_FILE)
print(f"took {time.perf_counter() - start:.2f} seconds")

print("rows, columns:", df.shape)
print("average points:", round(df["points"].mean(), 2))

train, val, test = make_splits(df)
print("train, val, test:", len(train), len(val), len(test))