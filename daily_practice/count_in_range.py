from bisect import bisect_left, bisect_right


def count_in_range(values, low, high):
    """Count values in [low, high] in an ascending list, including duplicates.

    Two binary searches locate the boundaries in O(log n) time without
    copying the matching slice. A reversed interval is empty.
    """
    if low > high:
        return 0
    return bisect_right(values, high) - bisect_left(values, low)


if __name__ == "__main__":
    readings = [-3, 0, 0, 2, 5, 5, 8]
    assert count_in_range(readings, 0, 5) == 5
    assert count_in_range(readings, 5, 5) == 2
    assert count_in_range(readings, 1, 4) == 1
    assert count_in_range(readings, -10, 10) == len(readings)
    assert count_in_range(readings, 9, 12) == 0
    assert count_in_range(readings, 5, 0) == 0
    assert count_in_range([], 0, 5) == 0
