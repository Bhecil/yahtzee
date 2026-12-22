import pyxel
from game import engine


# dice settings
DICE_SIZE = 25
DICE_OUTER_CORNERS = (
    (0, 0),
    (0, DICE_SIZE - 1),
    (DICE_SIZE - 1, 0),
    (DICE_SIZE - 1, DICE_SIZE - 1),
)
DICE_INNER_CORNERS = (
    (1, 1),
    (1, DICE_SIZE - 2),
    (DICE_SIZE - 2, 1),
    (DICE_SIZE - 2, DICE_SIZE - 2),
)
DICE_SPACING = 50
DICE_OFFSET = 15
PIP_SIZE = 3

# scorecards settings
SCORE_WIDTH = 112
SCORE_HEIGHT = 15
SCORE_GAP_X = SCORE_WIDTH + 8
SCORE_GAP_Y = SCORE_HEIGHT + 4
SCORE_NAMES = (
    "ONES",
    "TWOS",
    "THREES",
    "FOURS",
    "FIVES",
    "SIXES",
    "THREE OF A KIND",
    "FOUR OF A KIND",
    "FULL HOUSE",
    "SMALL STRAIGHT",
    "LARGE STRAIGHT",
    "YAHTZEE",
    "CHANCE",
)

# buttons rects
ROLL_BTN_RECT = (96, 50, 64, 15)
DICE_RECTS = []
for i in range(engine.NB_DICE):
    rect = (DICE_OFFSET + DICE_SPACING * i, DICE_OFFSET, DICE_SIZE, DICE_SIZE)
    DICE_RECTS.append(rect)

SCORE_RECTS = []
for x in range(2):
    for y in range(7):
        rect = (
            12 + SCORE_GAP_X * x,
            76 + SCORE_GAP_Y * y,
            SCORE_WIDTH,
            SCORE_HEIGHT,
        )
        SCORE_RECTS.append(rect)


# colors
BG_COLOR = 1
INK_COLOR = 0
SHADOW_COLOR = 5
DICE_COLOR = 7
DICE_KEPT_COLOR = 10
BTN_ON_COLOR = 11
BTN_OFF_COLOR = 13

# global variables
state = engine.new_game()


def update():
    if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
        if is_hovered(*ROLL_BTN_RECT):
            engine.roll_turn(state)
            return

        for i, d in enumerate(DICE_RECTS):
            if is_hovered(*d):
                engine.toggle_keep(state, i)
                return

        for i, s in enumerate(SCORE_RECTS):
            if is_hovered(*s) and i != 6:
                category = i if i in range(6) else i - 1
                engine.score_category(state, category)
                engine.next_turn(state)
                return


def draw():
    pyxel.cls(BG_COLOR)
    draw_dice()
    draw_roll_button()
    draw_scorecards()


def draw_dice():
    for i, d in enumerate(DICE_RECTS):
        x, y, _, _ = d

        # kept die
        if i in state["kept"]:
            y -= 3

            color = DICE_KEPT_COLOR
        else:
            color = SHADOW_COLOR

        # die shadow
        pyxel.rect(x + 2, y + 2, DICE_SIZE, DICE_SIZE, color)
        for cx, cy in DICE_OUTER_CORNERS:
            pyxel.pset(x + 2 + cx, y + 2 + cy, BG_COLOR)

        # die main box
        pyxel.rect(x, y, DICE_SIZE, DICE_SIZE, DICE_COLOR)

        # die border
        pyxel.rectb(x, y, DICE_SIZE, DICE_SIZE, INK_COLOR)
        for cx, cy in DICE_OUTER_CORNERS:
            pyxel.pset(x + cx, y + cy, BG_COLOR)
        pyxel.pset(x + DICE_SIZE - 1, y + DICE_SIZE - 1, color)
        for cx, cy in DICE_INNER_CORNERS:
            pyxel.pset(x + cx, y + cy, INK_COLOR)

        # die value
        draw_pips(i)


def draw_pips(i):
    value = state["dice"][i]
    if value is None:
        return

    x, y, _, _ = DICE_RECTS[i]

    if i in state["kept"]:
        y -= 3

    # top left and bottom right
    if value in [2, 3, 4, 5, 6]:
        pyxel.rect(x + 5, y + 5, PIP_SIZE, PIP_SIZE, INK_COLOR)
        pyxel.rect(x + 17, y + 17, PIP_SIZE, PIP_SIZE, INK_COLOR)
    # top right and bottom left
    if value in [4, 5, 6]:
        pyxel.rect(x + 17, y + 5, PIP_SIZE, PIP_SIZE, INK_COLOR)
        pyxel.rect(x + 5, y + 17, PIP_SIZE, PIP_SIZE, INK_COLOR)
    # midle left and right
    if value in [6]:
        pyxel.rect(x + 5, y + 11, PIP_SIZE, PIP_SIZE, INK_COLOR)
        pyxel.rect(x + 17, y + 11, PIP_SIZE, PIP_SIZE, INK_COLOR)
    # midle center
    if value in [1, 3, 5]:
        pyxel.rect(x + 11, y + 11, PIP_SIZE, PIP_SIZE, INK_COLOR)


def draw_roll_button():
    x, y, w, h = ROLL_BTN_RECT

    pyxel.rect(x + 2, y + 2, w, h, SHADOW_COLOR)
    color = BTN_ON_COLOR if engine.can_roll(state) else BTN_OFF_COLOR
    pyxel.rect(x, y, w, h, color)
    pyxel.rectb(x, y, w, h, INK_COLOR)
    pyxel.text(x + 16, y + 5, f"ROLL ({state['rolls_left']})", INK_COLOR)


def draw_scorecards():
    for i, s in enumerate(SCORE_RECTS):
        x, y, _, _ = s

        if i == 6:
            name_txt = "?"
            value = engine.get_bonus(state)
            box_color = 5 if value == 0 else 10
            txt_color = 7 if value == 0 else 0
        else:
            txt_color = 0
            category = i if i in range(6) else i - 1

            name_txt = SCORE_NAMES[category]
            value = state["scores"][category]

            if value is None:
                box_color = 11 if is_hovered(*s) else 7
                pyxel.rect(x + 2, y + 2, SCORE_WIDTH, SCORE_HEIGHT, SHADOW_COLOR)
            else:
                box_color = 13

        # box
        pyxel.rect(x, y, SCORE_WIDTH, SCORE_HEIGHT, box_color)
        pyxel.rectb(x, y, SCORE_WIDTH, SCORE_HEIGHT, INK_COLOR)

        # name
        pyxel.text(x + 5, y + 5, name_txt, txt_color)

        # value
        if value is not None:
            value_txt = str(value)
        elif None not in state["dice"]:
            value_txt = f"({engine.calculate_score(state['dice'], category)})"
        else:
            value_txt = "-"

        pyxel.text(x + 92, y + 5, value_txt, INK_COLOR)


def is_hovered(x, y, w, h):
    return pyxel.mouse_x in range(x, x + w) and pyxel.mouse_y in range(y, y + h)


def main():
    pyxel.init(256, 224, title="Yahtzee")
    pyxel.mouse(True)
    pyxel.run(update, draw)


if __name__ == "__main__":
    main()
