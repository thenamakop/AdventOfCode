from itertools import groupby

with open("input.txt") as f:
    s = f.read().strip()


def look_and_say(s):
    return "".join(str(len(list(run))) + digit for digit, run in groupby(s))


for _ in range(40):
    s = look_and_say(s)

print("Part 1:", len(s))
