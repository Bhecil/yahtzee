# Yahtzee (Python + Pyxel)

A minimalist, retro-style Yahtzee game built in Python using the Pyxel engine.

## Architecture & Roadmap

The project is split into 4 sequential feature branches, separating pure game logic from the GUI:

| Branch | Files | Responsibility |
| :--- | :--- | :--- |
| `feat/dice` | `dice.py`<br>`test_dice.py` | **The Dice Cup:** Manages 5 dice (`1`–`6`), hold/lock states, 3-roll turn limits, and turn resets. |
| `feat/scoring` | `scoring.py`<br>`test_scoring.py` | **The Rulebook:** Pure functions calculating scores for all 13 Yahtzee categories. |
| `feat/game` | `game.py`<br>`test_game.py` | **The Referee:** Connects dice and scoring, tracks the 13-turn scorecard, upper bonus (`63+`), and game-over state. |
| `feat/ui` | `main.py` | **The Screen (Pyxel):** Renders dice, buttons, and scorecard; handles mouse input with zero rule logic inside. |

## Project Structure

```text
yahtzee/
├── dice.py
├── test_dice.py
├── scoring.py
├── test_scoring.py
├── game.py
├── test_game.py
└── main.py
```

## Setup & Running Tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest pyxel
pytest
```
