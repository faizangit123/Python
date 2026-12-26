"""Return the first character that occurs only once, or None if none exists."""

from collections import Counter


def first_unique(text: str):
    counts = Counter(text)
    return next((char for char in text if counts[char] == 1), None)


if __name__ == "__main__":
    assert first_unique("swiss") == "w"
    assert first_unique("aabb") is None
    assert first_unique("") is None
    assert first_unique("Aa") == "A"
