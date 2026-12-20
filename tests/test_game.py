from game.game import new_game
from game.game import roll_turn
from game.game import toggle_keep


def test_new_game():
    state = new_game()
    assert state["dice"] == [None] * 5
    assert state["kept"] == []
    assert state["rolls_left"] == 3
    assert state["scores"] == [None] * 13


def test_roll_turn():
    state = new_game()

    # valid roll with kept dice
    state["dice"] = [6, 6, 6, 6, 6]
    state["kept"] = [0, 3]
    roll_turn(state)
    assert None not in state["dice"]
    assert state["dice"][0] == 6
    assert state["rolls_left"] == 2

    # invalid roll (no rolls left)
    state["rolls_left"] = 0
    dice = state["dice"].copy()
    roll_turn(state)
    assert state["rolls_left"] == 0
    assert state["dice"] == dice


def test_toggle_keep():
    state = new_game()

    # blocked if no rolls yet this turn
    toggle_keep(state, 0)
    assert 0 not in state["kept"]

    roll_turn(state)

    # adding a dice to keep
    toggle_keep(state, 1)
    assert 1 in state["kept"]

    # removing a kept dice
    toggle_keep(state, 1)
    assert 1 not in state["kept"]

    # passing a wrong index
    toggle_keep(state, 5)
    assert 5 not in state["kept"]
