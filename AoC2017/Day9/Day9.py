# Score the nested groups in a stream that is partly garbage. Remove the
# cancelled characters first, then the garbage; only braces and commas are
# left, so keep a depth counter and add it at every open brace.
# Part 2 counts the characters that were inside the garbage.

import re

def clean(stream):
    # "!" cancels the next character, then anything inside < > is rubbish
    return re.sub(r"<[^>]*>", "", re.sub(r"!.", "", stream))

def trash(stream):
    # add up how much rubbish there was
    return sum(map(len, re.findall(r"<([^>]*)>", re.sub(r"!.", "", stream))))

def score(stream):
    depth = total = 0
    for ch in clean(stream):
        # a group is worth more the deeper it sits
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

for garbage, size in [("<>", 0), ("<random characters>", 17), ("<<<<>", 3), ("<{!>}>", 2),
                      ("<!!>", 0), ("<!!!>>", 0), ('<{o"i!a,<{i<a>', 10)]:
    assert trash(garbage) == size

with open("input.txt") as f:
    stream = f.read().strip()

print("Part 1:", score(stream))
print("Part 2:", trash(stream))
