"""Day 2 lab: five small functions with type hints."""
from collections import Counter


def clip(value: float, low: float = 0.0, high: float = 1.0) -> float:
    """Keep value inside [low, high]."""
    return max(low, min(high, value))


def mean(values: list[float]) -> float:
    """Average of values. Raises ValueError on an empty list."""
    if not values:
        raise ValueError("mean() needs at least one value")
    return sum(values) / len(values)


def top_k(scores: dict[str, float], k: int = 3) -> list[str]:
    """Names of the k highest scores, best first."""
    return sorted(scores, key=lambda name: scores[name], reverse=True)[:k]


def count_labels(labels: list[str]) -> dict[str, int]:
    """How many times each label appears."""
    return dict(Counter(labels))


def classify(text: str, client) -> str:
    """Ask an LLM client if text is positive or negative."""
    prompt = f"Is this review positive or negative? Answer one word.\n\n{text}"
    answer = client.complete(prompt)
    return answer.strip().lower()


if __name__ == "__main__":
    print(clip(1.7), mean([1.0, 2.0, 4.0]), top_k({"a": 0.2, "b": 0.9}), count_labels(["x", "y", "x"]))