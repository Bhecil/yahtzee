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
PIP_SIZE = 3

# colors
BG_COLOR = 1
DICE_COLOR = 7
BORDER_COLOR = 0
SHADOW_COLOR = 5
PIP_COLORS = 0
BTN_ON_COLOR = 11
BTN_OFF_COLOR = 13
BTN_TXT_COLOR = 0

# global variables
state = engine.new_game()


def update():
    pass


def draw():
    pyxel.cls(BG_COLOR)
    draw_dice()
    draw_roll_button()


def draw_dice():
    i = 0

    for d in state["dice"]:
        # die shadow
        pyxel.rect(17 + 50 * i, 17, DICE_SIZE, DICE_SIZE, SHADOW_COLOR)
        for cx, cy in DICE_OUTER_CORNERS:
            pyxel.pset(17 + 50 * i + cx, 17 + cy, BG_COLOR)

        # die main box
        pyxel.rect(15 + 50 * i, 15, DICE_SIZE, DICE_SIZE, DICE_COLOR)

        # die border
        pyxel.rectb(15 + 50 * i, 15, DICE_SIZE, DICE_SIZE, BORDER_COLOR)
        for cx, cy in DICE_OUTER_CORNERS:
            pyxel.pset(15 + 50 * i + cx, 15 + cy, BG_COLOR)
        pyxel.pset(15 + 50 * i + DICE_SIZE - 1, 15 + DICE_SIZE - 1, SHADOW_COLOR)
        for cx, cy in DICE_INNER_CORNERS:
            pyxel.pset(15 + 50 * i + cx, 15 + cy, BORDER_COLOR)

        # die value
        if d is not None:
            draw_pips(d, i)

        i += 1


def draw_pips(value, i):
    # top left and bottom right
    if value in [2, 3, 4, 5, 6]:
        pyxel.rect(20 + 50 * i, 20, PIP_SIZE, PIP_SIZE, PIP_COLORS)
        pyxel.rect(32 + 50 * i, 32, PIP_SIZE, PIP_SIZE, PIP_COLORS)
    # top right and bottom left
    if value in [4, 5, 6]:
        pyxel.rect(32 + 50 * i, 20, PIP_SIZE, PIP_SIZE, PIP_COLORS)
        pyxel.rect(20 + 50 * i, 32, PIP_SIZE, PIP_SIZE, PIP_COLORS)
    # midle left and right
    if value in [6]:
        pyxel.rect(20 + 50 * i, 26, PIP_SIZE, PIP_SIZE, PIP_COLORS)
        pyxel.rect(32 + 50 * i, 26, PIP_SIZE, PIP_SIZE, PIP_COLORS)
    # midle center
    if value in [1, 3, 5]:
        pyxel.rect(26 + 50 * i, 26, PIP_SIZE, PIP_SIZE, PIP_COLORS)


def draw_roll_button():
    state["rolls_left"] = 0
    pyxel.rect(98, 52, 64, 15, SHADOW_COLOR)
    color = BTN_ON_COLOR if engine.can_roll(state) else BTN_OFF_COLOR
    pyxel.rect(96, 50, 64, 15, color)
    pyxel.rectb(96, 50, 64, 15, BORDER_COLOR)
    pyxel.text(112, 55, f"ROLL ({state['rolls_left']})", BTN_TXT_COLOR)


def is_hovered(x, y, w, h):
    return pyxel.mouse_x in range(x, x + w) and pyxel.mouse_y in range(y, y + h)


def main():
    pyxel.init(256, 224, title="Yahtzee")
    pyxel.mouse(True)
    pyxel.run(update, draw)


if __name__ == "__main__":
    main()
