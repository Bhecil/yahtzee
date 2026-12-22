import pyxel
from game import engine


state = engine.new_game()


def update():
    pass


def draw():
    pyxel.cls(1)


def main():
    pyxel.init(256, 224, title="Yahtzee")
    pyxel.mouse(True)
    pyxel.run(update, draw)


if __name__ == "__main__":
    main()
