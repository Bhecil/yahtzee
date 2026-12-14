# Yahtzee

Retro Yahtzee game written in Python with Pyxel.

## Architecture

- **`feat/dice`** (`dice.py`, `test_dice.py`): Handles rolling and selecting dice.
- **`feat/scoring`** (`scoring.py`, `test_scoring.py`): Calculates scores for all 13 Yahtzee categories.
- **`feat/game`** (`game.py`, `test_game.py`): Manages the game loop.
- **`feat/ui`** (`main.py`): Renders the Pyxel interface and handles player input.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest pyxel
pytest
```
