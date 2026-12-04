from calc import average, median


def test_average_single():
    assert average([4]) == 4


def test_median_sorted_odd():
    assert median([1, 2, 3]) == 2
