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
    match category:
        # Numbers
        case 0 | 1 | 2 | 3 | 4 | 5:
            return sum(d == category + 1 for d in dice) * (category + 1)
        # Three or Four of a Kind
        case 6 | 7:
            if any(dice.count(d) >= category - 3 for d in dice):
                return sum(dice)
        # Full House
        case 8:
            temp = []
            for d in dice:
                temp.append(dice.count(d))
            temp = sorted(set(temp))
            return 25 if temp == [2, 3] else 0
        # Small or Large Straights
        case 9 | 10:
            temp = sorted(dice)
            n = 4 if category == 9 else 5
            for a in range(6 - n):
                straight = 1
                for b in range(a, 4):
                    if temp[b + 1] - temp[b] > 1:
                        break
                    elif temp[b + 1] - temp[b] == 1:
                        straight += 1
                    if straight >= n:
                        return 30 if category == 9 else 40
            return 0
        # Yahtzee
        case 11:
            for d in dice:
                if d != dice[0]:
                    return 0
            return 50
        # Chance
        case 12:
            return sum(dice)

    return 0
