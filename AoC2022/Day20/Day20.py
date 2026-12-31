# Day 20: Grove Positioning System
#
# A circle of numbers gets "mixed": each number in turn moves forward or back by
# its own value, taken in the order they were first written down.
#
# Part 1: numbers can repeat, so shuffle their original positions around and not
# the values themselves. To move one, lift it out and drop it back in. With it
# lifted the circle is one shorter, so wrap around using length minus one.
#
# Part 2: multiply everything by a big key and mix ten times, keeping the same
# moving order each round. The big numbers cost nothing extra, because the
# remainder throws away all the full laps.


KEY = 811589153


def mix(numbers, rounds=1):
    # shuffle the starting positions, not the values, since values repeat
    order = list(range(len(numbers)))

    for _ in range(rounds):
        for who, value in enumerate(numbers):
            # lift it out, then drop it back that many places round the circle
            here = order.index(who)
            order.pop(here)
            order.insert((here + value) % len(order), who)

    # swap the positions back for the actual numbers
    return [numbers[i] for i in order]


def grove(mixed):
    # count on from the 0, going round again if we run off the end
    zero = mixed.index(0)
    return sum(mixed[(zero + step) % len(mixed)] for step in (1000, 2000, 3000))


example = [1, 2, -3, 3, -2, 0, 4]

assert grove(mix(example)) == 3
assert grove(mix([x * KEY for x in example], 10)) == 1623178306

with open("input.txt") as f:
    numbers = [int(x) for x in f.read().split()]

print("Part 1:", grove(mix(numbers)))
print("Part 2:", grove(mix([x * KEY for x in numbers], 10)))
