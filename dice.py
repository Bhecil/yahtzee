import random


def roll_dice():
    dice = []
    for d in range(5):
        dice.append(random.randint(1, 6))
    return dice


def main():
    print(roll_dice())


if __name__ == "__main__":
    main()
