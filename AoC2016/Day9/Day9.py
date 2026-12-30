# Jump from marker to marker and only add up lengths, never build the text.
# Part 2 also expands markers inside a repeated chunk, so measure the chunk by
# calling the same function on it, then multiply.

import re

marker = re.compile(r"\((\d+)x(\d+)\)")

def length(s, deep=False):
    total = i = 0
    while m := marker.search(s, i):
        # a marker like (3x5) means repeat the next 3 characters 5 times
        size, times = map(int, m.groups())
        # count the ordinary characters before the marker
        total += m.start() - i
        i = m.end() + size
        # part 2 only needs the length, so recurse instead of building the string
        if deep:
            size = length(s[m.end():i], True)
        total += size * times
    return total + len(s) - i

assert length("ADVENT") == 6
assert length("A(1x5)BC") == 7
assert length("(3x3)XYZ") == 9
assert length("A(2x2)BCD(2x2)EFG") == 11
assert length("(6x1)(1x3)A") == 6
assert length("X(8x2)(3x3)ABCY") == 18
assert length("(3x3)XYZ", True) == 9
assert length("X(8x2)(3x3)ABCY", True) == 20
assert length("(27x12)(20x12)(13x14)(7x10)(1x12)A", True) == 241920
assert length("(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN", True) == 445

with open("input.txt") as f:
    data = "".join(f.read().split())

print("Part 1:", length(data))
print("Part 2:", length(data, True))
