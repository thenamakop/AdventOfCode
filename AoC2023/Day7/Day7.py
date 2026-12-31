# Day 7: Camel Cards
#
# Each line is a hand of five cards and a bid. Line the hands up from weakest to
# strongest, then every hand wins its bid times its place in that line.
#
# Part 1: the hand type matters first (five of a kind down to high card), then
# the cards one at a time from the left.
#
# Part 2: J is now a joker. The best it can do is always to copy whichever card
# we already hold the most of. When breaking ties it is the weakest card.


ORDER = "23456789TJQKA"
JOKER_ORDER = "J23456789TQKA"


def hand_type(hand, jokers):
    # set the jokers aside and count what is left
    rest = hand.replace("J", "") if jokers else hand
    # how many of each card, biggest group first: a full house is [3, 2].
    # Python compares lists left to right, which ranks the types for us
    groups = sorted((rest.count(card) for card in set(rest)), reverse=True)
    # JJJJJ leaves nothing at all
    groups = groups or [0]
    # the jokers join the biggest group
    groups[0] += len(hand) - len(rest)
    return groups


def strength(hand, jokers):
    order = JOKER_ORDER if jokers else ORDER
    return hand_type(hand, jokers), [order.index(card) for card in hand]


def winnings(text, jokers=False):
    hands = [line.split() for line in text.strip().split("\n")]
    hands.sort(key=lambda pair: strength(pair[0], jokers))
    return sum(place * int(bid) for place, (hand, bid) in enumerate(hands, 1))


example = """
32T3K 765
T55J5 684
KK677 28
KTJJT 220
QQQJA 483
"""

assert winnings(example) == 6440
assert winnings(example, jokers=True) == 5905

with open("input.txt") as f:
    data = f.read()

print("Part 1:", winnings(data))
print("Part 2:", winnings(data, jokers=True))
