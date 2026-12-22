import re

marker = re.compile(r"\((\d+)x(\d+)\)")

def length(s):
    total = i = 0
    while m := marker.search(s, i):
        size, times = map(int, m.groups())
        total += m.start() - i + size * times
        i = m.end() + size
    return total + len(s) - i

assert length("ADVENT") == 6
assert length("A(1x5)BC") == 7
assert length("(3x3)XYZ") == 9
assert length("A(2x2)BCD(2x2)EFG") == 11
assert length("(6x1)(1x3)A") == 6
assert length("X(8x2)(3x3)ABCY") == 18

with open("input.txt") as f:
    data = "".join(f.read().split())

print("Part 1:", length(data))
