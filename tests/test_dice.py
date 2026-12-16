import pytest
from game.dice import roll_dice


def test_initial_roll():
    dice = [None] * 5
    dice = roll_dice(dice)
    assert len(dice) == 5
    for d in dice:
        assert d in range(1, 7)


@pytest.mark.parametrize(
    "dice, kept, expected",
    [
        ([2, 3, 5, 6, 1], [0, 3], [2, None, None, 6, None]),  # keep some
        ([2, 3, 5, 6, 1], [], [None, None, None, None, None]),  # keep none
        ([2, 3, 5, 6, 1], [0, 1, 2, 3, 4], [2, 3, 5, 6, 1]),  # keep all
    ],
)
def test_kept_roll(dice, kept, expected):
    for _ in range(30):
        new_dice = roll_dice(dice, kept)
        assert len(new_dice) == 5
        for i in range(5):
            if expected[i] is not None:
                assert new_dice[i] == expected[i]
            else:
                assert new_dice[i] in range(1, 7)
