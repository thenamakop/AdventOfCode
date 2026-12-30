# Day 17: Pyroclastic Flow
#
# Five rock shapes drop into a shaft seven wide, over and over. Before each fall
# a jet of gas nudges the rock left or right. It is a small game of Tetris where
# nothing rotates and full lines never clear.
#
# Part 1: just play it. Remember every filled square and drop 2022 rocks.
#
# Part 2: a trillion rocks is far too many, but the game starts repeating. If we
# see the same next rock, the same place in the jets and the same outline at the
# top of the tower again, everything from there plays out as before. So we jump
# over all the whole repeats at once and only play the leftovers.

# each rock is a list of (x, y) squares, with y = 0 being its bottom row
ROCKS = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]


def drop(jets, count):
    filled = set()
    top = 0
    jet = 0
    n = 0
    seen = {}
    skipped = 0
    # highest filled row in each of the seven columns
    peaks = [0] * 7

    while n < count:
        # how far below the top each column is, plus where we are in both cycles
        # (a very deep column is capped, rocks never get that far down anyway,
        # and without the cap one empty column would stop any state repeating)
        state = (n % len(ROCKS), jet % len(jets), tuple(min(top - p, 50) for p in peaks))
        if state in seen:
            old_n, old_top = seen[state]
            period = n - old_n
            repeats = (count - n) // period
            # jump ahead, and add the height we skipped at the very end
            n += repeats * period
            skipped += repeats * (top - old_top)
            # forget the old states so the leftover rocks are just played
            seen.clear()
            continue
        seen[state] = (n, top)

        shape = ROCKS[n % len(ROCKS)]
        # two from the left wall, three empty rows above the tower
        x, y = 2, top + 3

        def fits(x, y):
            return all(0 <= x + dx < 7 and y + dy >= 0 and (x + dx, y + dy) not in filled
                       for dx, dy in shape)

        while True:
            # the gas pushes first, but only if there is room
            push = 1 if jets[jet % len(jets)] == ">" else -1
            jet += 1
            if fits(x + push, y):
                x += push

            # then gravity, and if it cannot fall it has landed
            if not fits(x, y - 1):
                break
            y -= 1

        for dx, dy in shape:
            filled.add((x + dx, y + dy))
            top = max(top, y + dy + 1)
            peaks[x + dx] = max(peaks[x + dx], y + dy + 1)
        n += 1

    return top + skipped


example = ">>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>"

assert drop(example, 2022) == 3068
assert drop(example, 10**12) == 1514285714288

with open("input.txt") as f:
    jets = f.read().strip()

print("Part 1:", drop(jets, 2022))
print("Part 2:", drop(jets, 10**12))
