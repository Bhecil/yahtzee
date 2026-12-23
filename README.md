# Yahtzee

Retro Yahtzee game written in Python with Pyxel.

## About

This is a personal project. The rules are from the Yahtzee page over on [Hasbro](https://www.hasbro.com/common/instruct/Yahtzee.pdf).

My goal with Yahtzee was to practice unit testing and industry standard use of GIT (one dedicated branch per module, clear commit messages, etc). While the code itself was written 100% by hand, the code architecture was designed with the help of Gemini, who gave me tickets to follow, with function signatures and responsibilities.

## Architecture

- game/dice.py (tests/test_dice.py): Handles rolling and keeping dice.
- game/scoring.py (tests/test_scoring.py): Calculates scores for all 13 Yahtzee categories.
- game/engine.py (tests/test_engine.py): Manages turn progression, scorecard state, upper bonus, and game-over detection.
- main.py: Renders the Pyxel interface, runs the game loop and handles mouse input.

## Setup & Run

```
python3 -m venv .venv
source .venv/bin/activate
pip install pytest pyxel
python3 -m pytest -v
python3 main.py
```