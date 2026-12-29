# Day 3: Decorators, Two Sum, Jupyter, data management

## What I did
- Python deep-dive: closures and decorators. Labs: `@timed` and `@retry(max_attempts, backoff)`
- DSA: Two Sum (dict solution)
- AEFS lessons: 0.5 Jupyter Notebooks, 0.9 Data Management (quiz 3/3)
- Ship It: data_utils.py (load once, save a Parquet copy, 80/10/10 split)

## What I learned
- `hello` is the function itself. `hello()` runs it.
- A closure is an inner function that remembers the outer function's variables.
- A decorator wraps a function to add extra work. `@timed` above `slow_add` means `slow_add = timed(slow_add)`.
- `*args, **kwargs` in `def` collects the inputs. In a call, it passes them on.
- `@wraps(func)` keeps the function's real name.
- A decorator with settings, like `@retry(5, 1)`, needs three layers: settings, function, inputs.
- Backoff doubles the wait each time (1, 2, 4...), so a busy service gets time to recover.
- Two Sum: for each number, check if the number I need is already in the dict. O(n) instead of O(n²).
- Notebooks: explore in notebooks, ship in scripts. Use Restart & Run All before sharing.
- Parquet is smaller and faster than CSV because it stores data by column.
- Streaming reads one row at a time, like a generator.
- Train = learn, validation = choose, test = use once at the end. Use a seed so the split is always the same.

## Mistakes I made (review these)
- Wrote `func` instead of `func()`, so the function never ran.
- Wrote `func()` without `*args, **kwargs`, so the inputs were lost.
- Returned `func` from `retry` instead of `decorator`. Each layer returns the layer inside it.
- Thought the wait goes 2, 3. It doubles: 2, 4.
- Forgot `:` after `def`, and the indentation after `except`.

## Next
- Finish Day 3: Kaggle Pandas 1–3, Kaggle Python 6–7, interview answers
- Rewrite `@timed`, `@retry` and Two Sum from an empty file on 31 Dec