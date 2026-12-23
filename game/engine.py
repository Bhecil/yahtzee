from game.dice import roll_dice
from game.scoring import calculate_score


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
    if not can_roll(state):
        return

    state["dice"] = roll_dice(state["dice"], state["kept"])
    state["rolls_left"] -= 1


def toggle_keep(state, index):
    if state["rolls_left"] == MAX_ROLLS or index not in range(NB_DICE):
        return

    if index in state["kept"]:
        state["kept"].remove(index)
    else:
        state["kept"].append(index)


def score_category(state, category):
    if (
        category not in range(13)
        or state["scores"][category] is not None
        or state["rolls_left"] == MAX_ROLLS
        or None in state["dice"]
    ):
        return

    state["scores"][category] = calculate_score(state["dice"], category)


def next_turn(state):
    state["dice"] = [None] * NB_DICE
    state["kept"] = []
    state["rolls_left"] = MAX_ROLLS


def get_bonus(state):
    return 35 if get_numbers_score(state) >= 63 else 0


def get_numbers_score(state):
    sum_numbers = 0
    for category in range(6):
        if state["scores"][category] is not None:
            sum_numbers += state["scores"][category]

    return sum_numbers


def get_total_score(state):
    total_score = 0

    for score in state["scores"]:
        if score is not None:
            total_score += score

    total_score += get_bonus(state)

    return total_score


def is_game_over(state):
    return None not in state["scores"]


def can_roll(state):
    return not is_game_over(state) and state["rolls_left"] > 0
