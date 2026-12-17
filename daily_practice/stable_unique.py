def stable_unique(items):
    """Return the first occurrence of each hashable item, in input order."""
    return list(dict.fromkeys(items))


if __name__ == "__main__":
    assert stable_unique([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert stable_unique("banana") == ["b", "a", "n"]
    assert stable_unique(iter([])) == []
