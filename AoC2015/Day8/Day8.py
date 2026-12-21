import re

with open("input.txt") as f:
    lines = f.read().split()

code = sum(len(s) for s in lines)
# every escape sequence is one character in memory, quotes at both ends are dropped
memory = sum(len(re.sub(r'\\x..|\\.', "?", s[1:-1])) for s in lines)

# encoding adds two outer quotes and escapes every quote and backslash
encoded = sum(len(s) + 2 + s.count('"') + s.count("\\") for s in lines)

print("Part 1:", code - memory)
print("Part 2:", encoded - code)
