from collections.abc import Iterable


def sum_squares(values: Iterable[float]) -> float:
    """Provide a Python reference for the example Rust kernel."""
    return sum((value * value for value in values), 0.0)
