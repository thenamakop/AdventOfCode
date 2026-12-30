# Two players turn over their top cards and the higher one takes both, winner's
# card first, until someone has the whole deck. Just play it with two queues and
# score the winning deck, bottom card times 1, the next times 2 and so on. Part 2
# decides a round by a smaller game when both decks are long enough for their
# cards, and hands player 1 any game that repeats a position.

from collections import deque

def parse(text):
    return [[int(n) for n in block.split()[2:]] for block in text.strip().split("\n\n")]

def score(deck):
    return sum(place * card for place, card in enumerate(reversed(deck), 1))

def combat(decks):
    a, b = map(deque, decks)
    while a and b:
        # both turn over a card, the bigger one takes both
        x, y = a.popleft(), b.popleft()
        if x > y:
            a.extend((x, y))
        else:
            b.extend((y, x))
    return score(a or b)

def recursive(a, b):
    seen = set()
    while a and b:
        state = tuple(a), tuple(b)
        # we have had these exact hands before, so player 1 wins
        if state in seen:
            return True, a
        seen.add(state)
        x, y = a.popleft(), b.popleft()
        # enough cards left, so settle it with a smaller game
        if len(a) >= x and len(b) >= y:
            first, _ = recursive(deque(list(a)[:x]), deque(list(b)[:y]))
        else:
            first = x > y
        if first:
            a.extend((x, y))
        else:
            b.extend((y, x))
    return bool(a), a or b

def recursive_score(decks):
    _, deck = recursive(*map(deque, decks))
    return score(deck)

example = parse("Player 1:\n9\n2\n6\n3\n1\n\nPlayer 2:\n5\n8\n4\n7\n10")
assert combat(example) == 306
assert recursive_score(example) == 291
assert recursive_score([[43, 19], [2, 29, 14]])  # would loop forever otherwise

with open("input.txt") as f:
    decks = parse(f.read())

print("Part 1:", combat(decks))
print("Part 2:", recursive_score(decks))
