from game.engine import new_game
from game.engine import roll_turn
from game.engine import toggle_keep
from game.engine import score_category
from game.engine import next_turn
from game.engine import is_game_over
from game.engine import get_numbers_score
from game.engine import get_bonus
from game.engine import get_total_score
from game.engine import can_roll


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


def test_score_category():
    state = new_game()

    # blocked if no rolls yet this turn
    score_category(state, 0)
    assert state["scores"] == [None] * 13

    roll_turn(state)

    # blocked if wrong index
    score_category(state, 13)
    assert state["scores"] == [None] * 13

    # blocked if any of the dice is None
    state["dice"] = [None] * 5
    score_category(state, 0)
    assert state["scores"][0] == None

    # scoring a chance
    state["dice"] = [4] * 5
    score_category(state, 12)
    assert state["scores"][12] == 20

    # blocked if category has already been scored
    state["dice"] = [2] * 5
    score_category(state, 12)
    assert state["scores"][12] == 20


def test_next_turn():
    state = new_game()
    roll_turn(state)
    toggle_keep(state, 2)
    score_category(state, 0)
    next_turn(state)
    assert state["dice"] == [None] * 5
    assert state["kept"] == []
    assert state["rolls_left"] == 3
    assert state["scores"] != [None] * 13


def test_get_numbers_score():
    state = new_game()
    roll_turn(state)

    # begining of the game
    assert get_numbers_score(state) == 0

    # mid game highest score
    for category in range(6):
        die_value = category + 1
        state["dice"] = [die_value] * 5
        score_category(state, category)
    assert get_numbers_score(state) == 105


def test_get_bonus():
    state = new_game()
    roll_turn(state)

    # no bonus if sum of NUMBERS categories < 63
    assert get_bonus(state) == 0

    # bonus of 35 if sum of NUMBERS categories >= 63
    for category in range(6):
        die_value = category + 1
        state["dice"] = [die_value] * 5
        score_category(state, category)
    assert get_bonus(state) == 35


def test_get_total_score():
    state = new_game()

    # default score
    assert get_total_score(state) == 0

    # total score without bonus
    state["scores"][12] = 15
    assert get_total_score(state) == 15

    # total score with bonus
    for category in range(6):
        die_value = category + 1
        state["scores"][category] = die_value * 5
    assert get_total_score(state) == 155


def test_is_game_over():
    state = new_game()

    # not scored
    assert not is_game_over(state)

    # partially scored with 0
    state["scores"][5] = 24
    state["scores"][11] = 0
    assert not is_game_over(state)

    # fully scored
    for category in range(13):
        state["scores"][category] = 0
    assert is_game_over(state)


def test_can_roll():
    state = new_game()

    # begining of the game
    assert can_roll(state) == True

    # middle of a turn
    roll_turn(state)
    assert can_roll(state) == True

    # end of a turn
    state["rolls_left"] = 0
    assert can_roll(state) == False

    # end of the game
    state["rolls_left"] = 3
    for category in range(13):
        state["scores"][category] = 0
    assert can_roll(state) == False
