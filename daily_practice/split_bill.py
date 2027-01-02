def split_bill(total_cents: int, people: int) -> list[int]:
    """Split a nonnegative bill into whole cents without rounding errors.

    divmod gives the equal share and the number of leftover cents.
    Give one extra cent to each of the first few people in order.
    """
    if total_cents < 0 or people < 1:
        raise ValueError("The bill must be nonnegative and the group nonempty")

    share, extra = divmod(total_cents, people)
    return [share + 1] * extra + [share] * (people - extra)


if __name__ == "__main__":
    assert split_bill(1000, 3) == [334, 333, 333]
    assert split_bill(750, 2) == [375, 375]
    assert split_bill(2, 4) == [1, 1, 0, 0]
    assert split_bill(0, 2) == [0, 0]
    assert split_bill(125, 1) == [125]

    for bill, size in [(-1, 2), (100, 0), (100, -1)]:
        try:
            split_bill(bill, size)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected rejection of {bill=} and {size=}")
