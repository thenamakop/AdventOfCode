# A crab keeps moving three cups around a circle. Only who sits after whom
# matters, so keep a list where after[cup] is the next cup clockwise; a move then
# just repoints three entries. Part 1 reads the circle after cup 1. Part 2 is the
# same game with a million cups and ten million moves, which this handles as is.

def play(labels, moves, size=0):
    cups = [int(c) for c in labels]
    cups += range(len(cups) + 1, size + 1)
    after = [0] * (len(cups) + 1)
    for cup, following in zip(cups, cups[1:] + cups[:1]):
        after[cup] = following
    current = cups[0]
    for _ in range(moves):
        a = after[current]
        b = after[a]
        c = after[b]
        # lift three cups out by joining up the gap, then slot them back in elsewhere
        after[current] = after[c]
        # the next lower cup number, skipping any we are holding
        target = current - 1 or len(cups)
        while target in (a, b, c):
            target = target - 1 or len(cups)
        after[c] = after[target]
        after[target] = a
        current = after[current]
    return after

def order(after):
    cup, seen = after[1], ""
    while cup != 1:
        seen += str(cup)
        cup = after[cup]
    return seen

def stars(labels):
    after = play(labels, 10_000_000, 1_000_000)
    return after[1] * after[after[1]]

assert order(play("389125467", 10)) == "92658374"
assert order(play("389125467", 100)) == "67384529"
assert stars("389125467") == 149245887792

with open("input.txt") as f:
    labels = f.read().strip()

print("Part 1:", order(play(labels, 100)))
print("Part 2:", stars(labels))
