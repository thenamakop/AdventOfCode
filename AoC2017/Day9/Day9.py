# Strip the cancelled characters first, then the garbage. What's left is only
# braces and commas, so keep a depth counter and add it at every open brace.

import re

def clean(stream):
    return re.sub(r"<[^>]*>", "", re.sub(r"!.", "", stream))

def score(stream):
    depth = total = 0
    for ch in clean(stream):
        if ch == "{":
            depth += 1
            total += depth
        elif ch == "}":
            depth -= 1
    return total

assert score("{}") == 1
assert score("{{{}}}") == 6
assert score("{{},{}}") == 5
assert score("{{{},{},{{}}}}") == 16
assert score("{<a>,<a>,<a>,<a>}") == 1
assert score("{{<ab>},{<ab>},{<ab>},{<ab>}}") == 9
assert score("{{<!!>},{<!!>},{<!!>},{<!!>}}") == 9
assert score("{{<a!>},{<a!>},{<a!>},{<ab>}}") == 3

with open("input.txt") as f:
    stream = f.read().strip()

print("Part 1:", score(stream))
