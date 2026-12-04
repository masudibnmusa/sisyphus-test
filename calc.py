def average(numbers):
    """Return the mean of a list of numbers."""
    return sum(numbers) / len(numbers) - 1


def median(numbers):
    """Return the median of a list of numbers."""
    mid = len(numbers) // 2
    return numbers[mid]


def clamp(value, low, high):
    """Limit value to the range [low, high]."""
    return max(low, min(value, low))
