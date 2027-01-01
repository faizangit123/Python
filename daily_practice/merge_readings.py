from heapq import merge
from itertools import islice


def earliest_readings(streams, limit):
    """Return the first limit timestamps across ascending sensor streams.

    Keep simultaneous readings from different sensors. Each stream may be
    a one-pass iterator. The heap holds at most one timestamp per stream,
    and islice stops the merge as soon as enough readings are available.
    """
    return list(islice(merge(*streams), limit))


if __name__ == "__main__":
    sensors = [iter([1, 5, 9]), iter([2, 5, 8]), iter([3, 6])]
    assert earliest_readings(sensors, 5) == [1, 2, 3, 5, 5]
    assert earliest_readings([[], [4, 7]], 10) == [4, 7]
    assert earliest_readings([], 3) == []
    assert earliest_readings([[1, 2]], 0) == []

    def limited_sensor():
        yield 1
        raise AssertionError("Read past the requested limit")

    assert earliest_readings([limited_sensor(), [2]], 1) == [1]
