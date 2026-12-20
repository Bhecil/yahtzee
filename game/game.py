from game import dice
from game.dice import roll_dice


# rules
MAX_ROLLS = 3
NB_DICE = 5
NB_CATEGORIES = 13


def new_game():
    return {
        "dice": [None] * NB_DICE,
        "kept": [],
        "rolls_left": MAX_ROLLS,
        "scores": [None] * NB_CATEGORIES,
    }


def roll_turn(state):
    if state["rolls_left"] <= 0:
        return

    state["dice"] = roll_dice(state["dice"], state["kept"])
    state["rolls_left"] -= 1
