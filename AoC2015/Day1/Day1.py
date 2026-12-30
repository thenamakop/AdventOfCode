# The input is one long string of brackets, so just walk it once and keep a
# running floor number.
# Part 2 wants the first time we drop below zero, so note the position the first
# time it happens and never overwrite it.

with open("input.txt") as f:
    steps = f.read().strip()

floor = 0
basement = None

# "(" means up one floor, anything else means down one
for pos, ch in enumerate(steps, start=1):
    # climb or drop, and note the first step that takes us underground
    floor += 1 if ch == "(" else -1
    if basement is None and floor < 0:
        basement = pos

print("Part 1:", floor)
print("Part 2:", basement)
