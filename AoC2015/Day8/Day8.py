import re

with open("input.txt") as f:
    lines = f.read().split()

code = sum(len(s) for s in lines)
# every escape sequence is one character in memory, quotes at both ends are dropped
memory = sum(len(re.sub(r'\\x..|\\.', "?", s[1:-1])) for s in lines)

print("Part 1:", code - memory)
