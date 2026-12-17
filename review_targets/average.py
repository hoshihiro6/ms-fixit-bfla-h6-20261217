def average(numbers):
    """Return the arithmetic mean of the supplied numbers."""
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty collection")
    return sum(numbers) / len(numbers)
