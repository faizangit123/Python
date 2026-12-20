from itertools import groupby


def run_lengths(items):
    """Yield each value and its consecutive count without storing the full input."""
    for value, group in groupby(items):
        yield value, sum(1 for _ in group)


if __name__ == "__main__":
    assert list(run_lengths("aaabba")) == [("a", 3), ("b", 2), ("a", 1)]
    assert list(run_lengths(iter([0, 0, 1]))) == [(0, 2), (1, 1)]
    assert list(run_lengths("")) == []
