



def scale(value, minimum, maximum, width):
    """
    Scale a numerical value into a terminal character width.

    Args:
        value (float): The value to scale.
        minimum (float): Minimum value in the dataset.
        maximum (float): Maximum value in the dataset.
        width (int): Maximum output width.

    Returns:
        int: Scaled width between 0 and width.

    Raises:
        TypeError: If arguments have invalid types.
        ValueError: If width is negative.
    """

    if width < 0:
        raise ValueError("Width cannot be negative.")

    if maximum < minimum:
        raise ValueError("Maximum cannot be less than minimum.")

    if maximum == minimum:
        return width if value == maximum else 0

    normalized = (value - minimum) / (maximum - minimum)

    # Keep the result within the allowed range.
    normalized = max(0.0, min(1.0, normalized))

    return round(normalized * width)


def bin_counts(values, bins):
    """
    Divide numerical values into equally sized histogram bins.

    Args:
        values (iterable): Collection of numerical values.
        bins (int): Number of histogram bins.

    Returns:
        list[tuple]: Each tuple contains:
            (lower_bound, upper_bound, frequency)

    Raises:
        ValueError: If values are empty or bins is invalid.
        TypeError: If values contain non-numeric elements.
    """

    values = list(values)

    if not values:
        raise ValueError("Values cannot be empty.")

    if not isinstance(bins, int) or isinstance(bins, bool):
        raise TypeError("Bins must be an integer.")

    if bins <= 0:
        raise ValueError("Bins must be greater than zero.")

    if any(not isinstance(value, (int, float)) for value in values):
        raise TypeError("All values must be numeric.")

    if any(value != value or value in (float("inf"), float("-inf")) for value in values):
        raise ValueError("Values must be finite numbers.")

    minimum = min(values)
    maximum = max(values)

    # Handle datasets where all values are identical.
    if minimum == maximum:
        return [
            (minimum, maximum, len(values))
        ] + [
            (minimum, maximum, 0)
            for _ in range(bins - 1)
        ]

    bin_width = (maximum - minimum) / bins

    counts = [0] * bins

    for value in values:
        index = int((value - minimum) / bin_width)

        # Include the maximum value in the final bin.
        index = min(index, bins - 1)

        counts[index] += 1

    results = []

    for index in range(bins):
        lower = minimum + (index * bin_width)
        upper = minimum + ((index + 1) * bin_width)

        results.append((lower, upper, counts[index]))

    return results


from Vistrem.utils import scale, bin_counts

# Scaling
result = scale(50, 0, 100, 40)
print(result)
# Output: 20

# Histogram binning
data = [10, 20, 25, 30, 40, 45, 50]

result = bin_counts(data, 3)

for lower, upper, count in result:
    print(f"{lower:.2f} - {upper:.2f}: {count}")
  
