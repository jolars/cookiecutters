import pytest

from {{ cookiecutter.module_name }} import _native
from {{ cookiecutter.module_name }}.kernels import sum_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [([], 0.0), ([0.0], 0.0), ([-3.0, 4.0], 25.0), ([0.1, -0.2], 0.05)],
)
def test_sum_squares(values, expected):
    assert sum_squares(values) == pytest.approx(expected)
    assert _native.sum_squares(values) == pytest.approx(expected)
