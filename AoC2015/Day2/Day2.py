# Each box is independent: work out its paper and ribbon, then add them all up.
# Sorting the three sides first is the trick. The two smallest are then l and w,
# which gives both the slack (smallest face) and the shortest way around.

paper = 0
ribbon = 0

with open("input.txt") as f:
    for line in f:
        if not line.strip():
            continue
        # smallest side first
        l, w, h = sorted(int(n) for n in line.split("x"))
        # paper to cover the box, plus a bit extra the size of its smallest side
        paper += 2*l*w + 2*w*h + 2*h*l + l*w
        # ribbon goes round the smallest side, and the bow is as long as the box's volume
        ribbon += 2*(l + w) + l*w*h

print("Part 1:", paper)
print("Part 2:", ribbon)
