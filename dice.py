import random


def roll_dice(dice, kept=[]):
    for i in range(5):
        if i not in kept or dice[i] is None:
            dice[i] = random.randint(1, 6)
    return dice
