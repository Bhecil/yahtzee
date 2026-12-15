from game.dice import roll_dice


def test_initial_roll_dice():
    dice = [None] * 5
    dice = roll_dice(dice)
    assert len(dice) == 5
    for d in dice:
        assert d in range(1, 7)
