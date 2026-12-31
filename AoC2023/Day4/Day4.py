# Day 4: Scratchcards
#
# Each card lists the winning numbers, then the numbers we were given.
#
# Part 1: count how many of ours are winners. One match is worth 1 point and
# every extra match doubles it.
#
# Part 2: matches win copies of the cards below instead. Copies only ever go
# downwards, so one pass from the top knows how many of a card we hold by the
# time we get to it.


def matches(text):
    counts = []
    for line in text.strip().split("\n"):
        winning, ours = line.split(":")[1].split("|")
        # numbers on both sides of the bar
        counts.append(len(set(winning.split()) & set(ours.split())))
    return counts


def points(counts):
    # 1, 2, 4, 8... and nothing at all for a card with no match
    return sum(2 ** (n - 1) for n in counts if n)


def total_cards(counts):
    # start with one of each
    held = [1] * len(counts)
    for card, won in enumerate(counts):
        # every copy of this card wins one of each of the next few
        for below in range(card + 1, card + 1 + won):
            held[below] += held[card]
    return sum(held)


example = """
Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53
Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19
Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1
Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83
Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36
Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11
"""

assert points(matches(example)) == 13
assert total_cards(matches(example)) == 30

with open("input.txt") as f:
    cards = matches(f.read())

print("Part 1:", points(cards))
print("Part 2:", total_cards(cards))
