# Shuffle a deck with three tricks and track where cards go. Each trick moves the
# card at position p to a*p + b mod the deck size, so a whole shuffle is also
# just one pair (a, b). Part 1 applies it to card 2019.
# Part 2 has a huge deck shuffled a huge number of times and asks which card
# ends up at 2020. Square the pair repeatedly to get all the shuffles at once,
# then undo it with a modular inverse. The deck size is prime, so one exists.

def one_shuffle(lines, size):
    # a shuffle boils down to: new position = a times old position, plus b
    a, b = 1, 0
    for line in lines:
        word = line.split()[-1]
        # flip the deck, cut it, or deal it out in jumps
        if word == "stack":
            a, b = -a, -b - 1
        elif line.startswith("cut"):
            b -= int(word)
        else:
            a, b = a * int(word), b * int(word)
        a, b = a % size, b % size
    return a, b

def repeat(a, b, times, size):
    total_a, total_b = 1, 0
    while times:
        # double the number of shuffles each round instead of doing them one by one
        if times & 1:
            total_a, total_b = a * total_a % size, (a * total_b + b) % size
        a, b = a * a % size, (a * b + b) % size
        times >>= 1
    return total_a, total_b

def position(lines, size, card):
    a, b = one_shuffle(lines, size)
    return (a * card + b) % size

def card_at(lines, size, times, place):
    a, b = repeat(*one_shuffle(lines, size), times, size)
    # run the sum backwards to find which card landed here
    return (place - b) * pow(a, -1, size) % size

def check(steps, result):
    lines = steps.split(", ")
    deck = [int(card) for card in result.split()]
    assert [deck[position(lines, 10, card)] for card in range(10)] == list(range(10))

check("deal with increment 7, deal into new stack, deal into new stack",
      "0 3 6 9 2 5 8 1 4 7")
check("cut 6, deal with increment 7, deal into new stack",
      "3 0 7 4 1 8 5 2 9 6")
check("deal with increment 7, deal with increment 9, cut -2",
      "6 3 0 7 4 1 8 5 2 9")
check("deal into new stack, cut -2, deal with increment 7, cut 8, cut -4, "
      "deal with increment 7, cut 3, deal with increment 9, "
      "deal with increment 3, cut -1",
      "9 2 5 8 1 4 7 0 3 6")

# repeating must match doing the shuffle five times over
tricks = ["cut 6", "deal with increment 7", "deal into new stack"]
place = 3
for _ in range(5):
    place = position(tricks, 11, place)
assert card_at(tricks, 11, 5, place) == 3

with open("input.txt") as f:
    lines = f.read().split("\n")[:-1]

print("Part 1:", position(lines, 10007, 2019))
print("Part 2:", card_at(lines, 119315717514047, 101741582076661, 2020))
