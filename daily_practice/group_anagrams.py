from collections import defaultdict


def group_anagrams(words):
    """Group case-insensitive anagrams in order of first appearance."""
    groups = defaultdict(list)
    for word in words:
        key = tuple(sorted(word.casefold()))
        groups[key].append(word)
    return list(groups.values())


if __name__ == "__main__":
    assert group_anagrams(["Eat", "bat", "tea"]) == [["Eat", "tea"], ["bat"]]
    assert group_anagrams(["", "a", ""]) == [["", ""], ["a"]]
    assert group_anagrams([]) == []
