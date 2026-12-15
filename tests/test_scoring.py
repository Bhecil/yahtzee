import pytest
from game.scoring import calculate_score


@pytest.mark.parametrize(
    "dice, category, expected",
    [
        ([6, 2, 4, 3, 5], 0, 0),  # 0 1s
        ([3, 1, 3, 5, 6], 2, 6),  #  2 3s
        ([3, 4, 4, 2, 4], 3, 12),  # 3 4s
        ([6, 6, 6, 6, 6], 5, 30),  # 5 6s
    ],
)
def test_numbers_calculate_score(dice, category, expected):
    assert calculate_score(dice, category) == expected
