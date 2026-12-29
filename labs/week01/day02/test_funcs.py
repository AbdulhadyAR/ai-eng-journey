"""Tests for funcs.py: parametrize, fixtures, and a mocked LLM client."""
from unittest.mock import Mock

import pytest

from funcs import classify, clip, count_labels, mean, top_k


# --- clip: one test, many inputs (parametrize) ---
@pytest.mark.parametrize(
    "value, low, high, expected",
    [
        (1.7, 0.0, 1.0, 1.0),    # above the range
        (-3.0, 0.0, 1.0, 0.0),   # below the range
        (0.4, 0.0, 1.0, 0.4),    # inside the range
        (5.0, 0.0, 10.0, 5.0),   # custom high
    ],
)
def test_clip(value, low, high, expected):
    assert clip(value, low, high) == expected


# --- mean ---
@pytest.mark.parametrize(
    "values, expected",
    [
        ([2.0, 4.0], 3.0),
        ([5.0], 5.0),
        ([1.0, 2.0, 4.0], pytest.approx(2.3333, rel=1e-3)),
    ],
)
def test_mean(values, expected):
    assert mean(values) == expected


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])


# --- top_k: shared data (fixture) ---
@pytest.fixture
def scores():
    return {"cat": 0.9, "dog": 0.4, "car": 0.7}


def test_top_k(scores):
    assert top_k(scores, k=2) == ["cat", "car"]


def test_top_k_default_returns_all_three(scores):
    assert top_k(scores) == ["cat", "car", "dog"]


def test_top_k_does_not_change_input(scores):
    before = dict(scores)
    top_k(scores, k=1)
    assert scores == before


# --- count_labels ---
def test_count_labels():
    assert count_labels(["cat", "dog", "cat"]) == {"cat": 2, "dog": 1}


def test_count_labels_empty():
    assert count_labels([]) == {}


# --- classify: fake LLM (mock), runs offline ---
@pytest.fixture
def fake_client():
    return Mock()


@pytest.mark.parametrize(
    "raw_answer, expected",
    [
        ("  Positive\n", "positive"),
        ("NEGATIVE", "negative"),
    ],
)
def test_classify_cleans_answer(fake_client, raw_answer, expected):
    fake_client.complete.return_value = raw_answer
    assert classify("some review", fake_client) == expected


def test_classify_sends_text_in_prompt(fake_client):
    fake_client.complete.return_value = "positive"
    classify("great movie", fake_client)
    fake_client.complete.assert_called_once()
    prompt = fake_client.complete.call_args.args[0]
    assert "great movie" in prompt