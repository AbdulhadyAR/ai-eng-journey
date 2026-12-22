import json
with open("big.jsonl", "w") as f:
    for i in range(100_000):
        f.write(json.dumps({"id": i, "text": "hello " * 20}) + "\n")
def read_all(path):
    l = []
    with open(path) as f:
        for line in f:
            l.append(json.loads(line))
    return l
def read_batches(path, size=64):
    batch = []
    with open(path) as f:
        for line in f:
            batch.append(json.loads(line))
            if len(batch) == size:
                yield batch
                batch = []
    if batch:
        yield batch

import tracemalloc
tracemalloc.start()
data = read_all("big.jsonl")
print("list:", tracemalloc.get_traced_memory()[1] / 1e6, "MB peak")
tracemalloc.stop()

tracemalloc.start()
for batch in read_batches("big.jsonl"):
    pass                     
print("generator:", tracemalloc.get_traced_memory()[1] / 1e6, "MB peak")
tracemalloc.stop()

# RESULTS
# list:      46.9 MB
# generator:  0.08 MB  (about 570x less)
#
# CONCLUSION
# The list loads all 100,000 records into memory at once.
# The generator keeps only 64 records at a time, so memory stays small even for huge files.
# Use a generator for big data; use a list for small data or when you need len() or indexing.