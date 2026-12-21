import re

with open("input.txt") as f:
    text = f.read()

def total(s):
    return sum(int(n) for n in re.findall(r"-?\d+", s))

assert total("[1,2,3]") == 6
assert total('{"a":2,"b":4}') == 6
assert total("[[[3]]]") == 3
assert total('{"a":{"b":4},"c":-1}') == 3
assert total('{"a":[-1,1]}') == 0
assert total('[-1,{"a":1}]') == 0
assert total("[]") == 0
assert total("{}") == 0

print("Part 1:", total(text))
