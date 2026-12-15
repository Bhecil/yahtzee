"""
=== NUMBERS:
 0. Ones
 1. Twos
 2. Threes
 3. Fours
 4. Fives
 5. Sixes
=== SPECIALS
 6. Three of a Kind
 7. Four of a Kind
 8. Full House
 9. Small Straight
10. Large Straight
11. Yahtzee
12. Chance
"""


def calculate_score(dice, category):
    if category in range(6):  # numbers
        return sum(d == category + 1 for d in dice) * (category + 1)
