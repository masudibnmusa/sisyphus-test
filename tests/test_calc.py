from calc import average, clamp, median


def test_average_single():
    assert average([4]) == 4


def test_median_sorted_odd():
    assert median([1, 2, 3]) == 2


def test_clamp_below_range():
    assert clamp(-5, 0, 10) == 0
