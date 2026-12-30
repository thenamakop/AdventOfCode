# A tiny processor with one number, X, starting at 1. noop takes one cycle and
# addx takes two, changing X only at the end. Split the program into words and
# each word is exactly one cycle, with a number meaning "add me after this one".
# Part 1 samples X every 40 cycles. Part 2 is a 40 wide screen drawing one pixel
# per cycle, lit when X is within one of the column. Read the letters off it.

def values(program):
    # the value of X during each cycle, in order
    x = 1
    during = []
    for word in program.split():
        during.append(x)
        if word not in ("noop", "addx"):
            x += int(word)
    return during

def strength(during):
    # cycles are counted from 1, so cycle 20 is at position 19
    return sum(c * during[c - 1] for c in range(20, 221, 40))

def screen(during):
    pixels = "".join("#" if abs(x - i % 40) <= 1 else "."
                     for i, x in enumerate(during))
    # cut the long strip into rows of 40
    return "\n".join(pixels[i:i + 40] for i in range(0, len(pixels), 40))

# the larger example program, with the line breaks squashed to save space
example = """
addx 15 addx -11 addx 6 addx -3 addx 5 addx -1 addx -8 addx 13 addx 4 noop
addx -1 addx 5 addx -1 addx 5 addx -1 addx 5 addx -1 addx 5 addx -1 addx -35
addx 1 addx 24 addx -19 addx 1 addx 16 addx -11 noop noop addx 21 addx -15
noop noop addx -3 addx 9 addx 1 addx -3 addx 8 addx 1 addx 5 noop noop noop
noop noop addx -36 noop addx 1 addx 7 noop noop noop addx 2 addx 6 noop noop
noop noop noop addx 1 noop noop addx 7 addx 1 noop addx -13 addx 13 addx 7
noop addx 1 addx -33 noop noop noop addx 2 noop noop noop addx 8 noop addx -1
addx 2 addx 1 noop addx 17 addx -9 addx 1 addx 1 addx -3 addx 11 noop noop
addx 1 noop addx 1 noop noop addx -13 addx -19 addx 1 addx 3 addx 26 addx -30
addx 12 addx -1 addx 3 addx 1 noop noop noop addx -9 addx 18 addx 1 addx 2
noop noop addx 9 noop noop noop addx -1 addx 2 addx -37 addx 1 addx 3 noop
addx 15 addx -21 addx 22 addx -6 addx 1 noop addx 2 addx 1 noop addx -10 noop
noop addx 20 addx 1 addx 2 addx 2 addx -6 addx -11 noop noop noop
"""
assert strength(values(example)) == 13140
assert screen(values(example)) == """\
##..##..##..##..##..##..##..##..##..##..
###...###...###...###...###...###...###.
####....####....####....####....####....
#####.....#####.....#####.....#####.....
######......######......######......####
#######.......#######.......#######....."""

with open("input.txt") as f:
    during = values(f.read())

print("Part 1:", strength(during))
print("Part 2:")
print(screen(during))
