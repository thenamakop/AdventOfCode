# The input is a drawing of crate stacks, a blank line, then a list of moves.
# In the drawing the letters sit every fourth column, so read each column from
# the top down to get a stack. A move is just cutting crates off the top of one
# stack and putting them on another.
# Part 1's crane lifts one crate at a time, so the lifted bunch lands upside
# down. Part 2's lifts the whole bunch, so it keeps its order.

import re

def solve(text, one_at_a_time):
    drawing, moves = text.split("\n\n")
    # drop the row of stack numbers
    rows = drawing.split("\n")[:-1]
    width = max(map(len, rows))
    # letters are in columns 1, 5, 9 and so on; the top crate comes first
    stacks = ["".join(row.ljust(width)[i] for row in rows).strip()
              for i in range(1, width, 4)]

    # each move says how many crates, from which stack, to which
    for line in moves.strip().split("\n"):
        n, a, b = map(int, re.findall(r"\d+", line))
        lifted = stacks[a - 1][:n]
        # lifting them one by one lands them in the opposite order
        if one_at_a_time:
            lifted = lifted[::-1]
        stacks[a - 1] = stacks[a - 1][n:]
        stacks[b - 1] = lifted + stacks[b - 1]

    # read off the top crate of every stack
    return "".join(s[:1] for s in stacks)

example = """    [D]
[N] [C]
[Z] [M] [P]
 1   2   3

move 1 from 2 to 1
move 3 from 1 to 3
move 2 from 2 to 1
move 1 from 1 to 2
"""
assert solve(example, True) == "CMZ"
assert solve(example, False) == "MCD"

with open("input.txt") as f:
    text = f.read()

print("Part 1:", solve(text, True))
print("Part 2:", solve(text, False))
