def pair_sum(numbers, target):
    """Return the earliest finishing pair of indices, or None if no pair exists."""
    first_seen = {}
    for i, number in enumerate(numbers):
        other = target - number
        if other in first_seen:
            return first_seen[other], i
        first_seen.setdefault(number, i)
    return None


if __name__ == "__main__":
    assert pair_sum([3, 3], 6) == (0, 1)
    assert pair_sum([3], 6) is None
    assert pair_sum([-1, 4, -1, 6], 5) == (0, 3)
    assert pair_sum([], 0) is None
