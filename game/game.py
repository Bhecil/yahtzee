# rules
MAX_ROLLS = 3
NB_DICE = 5
NB_CATEGORIES = 13


def new_game():
    return {
        "dice": [None] * NB_DICE,
        "kept": [None] * NB_DICE,
        "rolls_left": MAX_ROLLS,
        "scores": [None] * NB_CATEGORIES,
    }
