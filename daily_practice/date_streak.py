from datetime import date, timedelta
from itertools import pairwise


def longest_streak(days):
    """Return the longest run of consecutive calendar days in an iterable of dates.

    Multiple entries on the same day count once. Sorting the unique dates
    puts each pair of neighbouring days side by side, even across years.
    """
    ordered = sorted(set(days))
    if not ordered:
        return 0

    current = longest = 1
    one_day = timedelta(days=1)
    for previous, day in pairwise(ordered):
        current = current + 1 if day - previous == one_day else 1
        longest = max(longest, current)
    return longest


if __name__ == "__main__":
    new_year = date(2027, 1, 1)
    assert longest_streak([]) == 0
    assert longest_streak([new_year, new_year]) == 1
    assert longest_streak([new_year, date(2026, 12, 31), date(2027, 1, 2)]) == 3
    assert longest_streak([date(2024, 2, 28), date(2024, 3, 1)]) == 1
    assert longest_streak([date(2024, 2, 29), date(2024, 3, 1)]) == 2
    assert longest_streak(date(2026, 5, d) for d in [1, 2, 4, 5, 6, 9]) == 3
