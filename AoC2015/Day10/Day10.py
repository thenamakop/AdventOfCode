# "Say what you see" is just grouping equal neighbouring digits, which groupby
# does: write the group's length, then the digit.
# Apply it 40 times, then 10 more for part 2. The string grows quickly but stays
# manageable.

from itertools import groupby

with open("input.txt") as f:
    s = f.read().strip()


def look_and_say(s):
    # "111" becomes "31", meaning three ones
    return "".join(str(len(list(run))) + digit for digit, run in groupby(s))


# read the string aloud 40 times over
for _ in range(40):
    s = look_and_say(s)
p1 = len(s)

# 50 steps from the start is just 10 more from here
for _ in range(10):
    s = look_and_say(s)

print("Part 1:", p1)
print("Part 2:", len(s))
