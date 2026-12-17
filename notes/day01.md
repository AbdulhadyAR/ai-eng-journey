# Day 1: Setup, Git, Python environments, Big-O

## What I did
- Set up my repo `ai-eng-journey` with a README and .gitignore
- DSA: Contains Duplicate (set solution) + timing lab (list vs deque, list vs set)
- AEFS lessons: 0.1 Dev Environment, 0.2 Git & Collaboration, 0.6 Python Environments
- Ship It: check_env.py + env-check prompt
- Answer bank: 3 interview answers (dict lookup, list/tuple/set, venvs)
- Kaggle Python: lessons 1–3

## What I learned
- Git flow is Add → Commit → Push. Commit saves on my laptop; only push puts it on GitHub.
- Branches: `git checkout -b` makes a branch. To merge, stand on main, then `git merge other-branch`.
- `.gitignore` keeps out model files (.pt, .safetensors), .env (API keys) and .venv.
- Venvs isolate each project's packages (torch 2.1 vs 2.4 can live side by side).
- `uv venv` → `source .venv/bin/activate` → `uv pip install ...`
- Lockfile (uv.lock) = the recipe, commit it. `.venv` = the meal, ignore it.
- Set/dict lookup is O(1) average because they are hash tables. List lookup is O(n).
- `list.insert(0, x)` is O(n) per insert, because every item shifts. deque.appendleft is O(1).

## Mistakes I made (review these)
- Mixed up the Git order once (commit before add). Remember: A, C, P.
- Forgot that a new terminal needs `source .venv/bin/activate` again.
- `which python` showing `/usr/bin/python` means the venv is OFF.
- Doing an O(n) step n times = O(n²), not O(n).
- Lists can't be dict keys (mutable = not hashable); tuples can.
- New for me: heapq (smallest item at h[0], push/pop O(log n)).

## Next
- Day 2: Python for AI engineering (type hints, pytest, mocking)
