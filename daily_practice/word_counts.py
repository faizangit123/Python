import re
from collections import Counter


def word_counts(text):
    """Count case-insensitive words, allowing apostrophes inside a word."""
    words = re.findall(r"[^\W_]+(?:'[^\W_]+)*", text.casefold())
    return Counter(words)


if __name__ == "__main__":
    assert word_counts("Tea, tea! Cake?") == {"tea": 2, "cake": 1}
    assert word_counts("It's IT'S") == {"it's": 2}
    assert word_counts("...") == {}
