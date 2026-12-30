# Steer a submarine with "forward", "down" and "up" commands, then multiply how
# far along it got by how deep it is.
# Part 1 has down and up change the depth directly. Part 2 says they only tilt
# the nose, and forward then moves along and dives by the tilt times the step.
# The tilt is the same running total as part 1's depth, so one pass does both.

def dive(lines):
    along = tilt = depth = 0
    # follow the commands one by one, keeping track of where we are
    for line in lines:
        word, step = line.split()
        step = int(step)
        if word == "forward":
            along += step
            depth += tilt * step
        elif word == "down":
            tilt += step
        else:
            tilt -= step
    # first answer treats the tilt as the depth, second uses the real depth
    return along * tilt, along * depth

example = ["forward 5", "down 5", "forward 8", "up 3", "down 8", "forward 2"]
assert dive(example) == (150, 900)

with open("input.txt") as f:
    part1, part2 = dive(f.readlines())

print("Part 1:", part1)
print("Part 2:", part2)
