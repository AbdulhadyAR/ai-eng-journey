"""Day 3: two decorators, @timed and @retry."""
import time
from functools import wraps


def timed(func):
    """Print how long a function took."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.2f} seconds")
        return result
    return wrapper


def retry(max_attempts, backoff):
    """Try again after a ValueError, and wait longer each time."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except ValueError:
                    if attempt == max_attempts - 1:
                        raise
                    wait = backoff * 2 ** attempt
                    print(f"trying again in {wait} seconds")
                    time.sleep(wait)
        return wrapper
    return decorator


if __name__ == "__main__":
    @timed
    def slow_add(a, b):
        time.sleep(1)
        return a + b

    print(slow_add(2, 3))

    calls = 0

    @retry(5, 1)
    def flaky():
        global calls
        calls += 1
        if calls < 3:
            raise ValueError("failed")
        return "worked"

    print(flaky())