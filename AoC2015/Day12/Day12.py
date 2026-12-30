# Part 1 needs no JSON parsing at all: pull every number out with a regex.
# Part 2 depends on structure (skip any object holding "red"), so now parse it
# and recurse through lists and objects. Lists containing "red" still count.

import json
import re

with open("input.txt") as f:
    text = f.read()

def total(s):
    return sum(int(n) for n in re.findall(r"-?\d+", s))

def no_red(x):
    if isinstance(x, int):
        return x
    # go inside lists and objects to reach every number
    if isinstance(x, list):
        return sum(no_red(i) for i in x)
    if isinstance(x, dict):
        # an object containing "red" is ignored completely
        if "red" in x.values():
            return 0
        return sum(no_red(i) for i in x.values())
    return 0

assert total("[1,2,3]") == 6
assert total('{"a":2,"b":4}') == 6
assert total("[[[3]]]") == 3
assert total('{"a":{"b":4},"c":-1}') == 3
assert total('{"a":[-1,1]}') == 0
assert total('[-1,{"a":1}]') == 0
assert total("[]") == 0
assert total("{}") == 0

assert no_red([1, 2, 3]) == 6
assert no_red([1, {"c": "red", "b": 2}, 3]) == 4
assert no_red({"d": "red", "e": [1, 2, 3, 4], "f": 5}) == 0
assert no_red([1, "red", 5]) == 6

print("Part 1:", total(text))
print("Part 2:", no_red(json.loads(text)))
