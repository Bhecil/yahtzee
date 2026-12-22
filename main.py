import pyxel
from game import engine


# dice settings
DICE_SIZE = 24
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

# colors
BG_COLOR = 1
DICE_COLOR = 7
BORDER_COLOR = 0
SHADOW_COLOR = 5

# global variables
state = engine.new_game()


def update():
    pass


def draw():
    pyxel.cls(BG_COLOR)
    draw_dice()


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
        # TO IMPLEMENT

        i += 1


def main():
    pyxel.init(256, 224, title="Yahtzee")
    pyxel.mouse(True)
    pyxel.run(update, draw)


if __name__ == "__main__":
    main()
