def longest_distinct(text):
    """Track the longest duplicate-free window in a single pass."""
    last_seen = {}
    start = best = 0
    for end, char in enumerate(text):
        if char in last_seen:
            start = max(start, last_seen[char] + 1)
        last_seen[char] = end
        best = max(best, end - start + 1)
    return best


if __name__ == "__main__":
    assert longest_distinct("abba") == 2
    assert longest_distinct("pwwkew") == 3
    assert longest_distinct("aaaa") == 1
    assert longest_distinct("") == 0
