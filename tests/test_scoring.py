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
def test_numbers_scoring(dice, category, expected):
    assert calculate_score(dice, category) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 3, 2, 2, 1], 10),  # exact match
        ([4, 4, 4, 4, 1], 17),  # one more
        ([2, 5, 2, 4, 6], 0),  # one less
        ([2, 3, 5, 4, 6], 0),  # no match
    ],
)
def test_three_of_a_kind_scoring(dice, expected):
    assert calculate_score(dice, 6) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 3, 2, 2, 2], 11),  # exact match
        ([4, 4, 4, 4, 4], 20),  # one more
        ([3, 5, 3, 3, 6], 0),  # one less
        ([2, 3, 5, 4, 6], 0),  # no match
    ],
)
def test_four_of_a_kind_scoring(dice, expected):
    assert calculate_score(dice, 7) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 3, 3, 2, 2], 25),  # exact match
        ([4, 4, 6, 4, 4], 0),  # no match
        ([5, 5, 5, 5, 5], 0),  # yahtzee
        ([5, 5, 1, 1, 6], 0),  # 2 pairs
    ],
)
def test_full_house_scoring(dice, expected):
    assert calculate_score(dice, 8) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([3, 4, 6, 4, 5], 30),  # 1st straight
        ([6, 1, 3, 2, 4], 30),  # 2nd straight
        ([4, 2, 6, 3, 4], 0),  # no match
        ([1, 4, 2, 5, 3], 30),  # large straight
    ],
)
def test_small_straight_scoring(dice, expected):
    assert calculate_score(dice, 9) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 4, 2, 5, 3], 40),  # low straight
        ([6, 3, 2, 5, 4], 40),  # high straight
        ([4, 2, 6, 3, 4], 0),  # no match
        ([4, 3, 5, 4, 2], 0),  # small straight
    ],
)
def test_large_straight_scoring(dice, expected):
    assert calculate_score(dice, 10) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([6, 6, 6, 6, 6], 50),  # small Yahtzee
        ([1, 1, 1, 1, 1], 50),  # big Yahtzee
        ([3, 3, 3, 3, 2], 0),  # almost match
        ([4, 2, 5, 1, 4], 0),  # no match
    ],
)
def test_yahtzee_scoring(dice, expected):
    assert calculate_score(dice, 11) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([6, 6, 6, 6, 6], 30),  # highest chance
        ([1, 1, 1, 1, 1], 5),  # lowest chance
        ([3, 5, 1, 4, 1], 14),  # mixed chance
    ],
)
def test_chance_scoring(dice, expected):
    assert calculate_score(dice, 12) == expected
