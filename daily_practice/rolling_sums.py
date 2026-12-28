from collections import deque


def rolling_sums(readings, width):
    """Yield the sum of each complete window of width consecutive integers.

    Pass a positive integer width. Keep only the current window so even a
    one-pass stream takes O(width) space and O(1) work per new reading.
    """
    if width < 1:
        raise ValueError("width must be positive")

    window = deque()
    total = 0
    for reading in readings:
        if len(window) == width:
            total -= window.popleft()
        window.append(reading)
        total += reading
        if len(window) == width:
            yield total


if __name__ == "__main__":
    assert list(rolling_sums(iter([4, -2, 3, 7, 0]), 3)) == [5, 8, 10]
    assert list(rolling_sums([0, -1, 2], 1)) == [0, -1, 2]
    assert list(rolling_sums([1, 2], 3)) == []
    assert list(rolling_sums([], 1)) == []
    try:
        list(rolling_sums([1], 0))
    except ValueError:
        pass
    else:
        raise AssertionError("A zero-width window must be rejected")
