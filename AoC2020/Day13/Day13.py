# Buses leave every "id" minutes. Part 1 finds the shortest wait after you
# arrive. Part 2 wants the first time where each bus leaves as many minutes later
# as its place in the list: fix one bus at a time, stepping by the product of the
# ones already fixed so they stay right.

def parse(line):
    return [(offset, int(bus)) for offset, bus in enumerate(line.split(",")) if bus != "x"]

def next_bus(start, line):
    # -start % bus is the number of minutes until that bus next comes
    wait, bus = min((-start % bus, bus) for _, bus in parse(line))
    return wait * bus

def lineup(line):
    time, step = 0, 1
    for offset, bus in parse(line):
        # move ahead until this bus also fits, without upsetting the earlier ones
        while (time + offset) % bus:
            time += step
        step *= bus
    return time

assert next_bus(939, "7,13,x,x,59,x,31,19") == 295
assert lineup("7,13,x,x,59,x,31,19") == 1068781
assert lineup("17,x,13,19") == 3417
assert lineup("1789,37,47,1889") == 1202161486

with open("input.txt") as f:
    start, line = f.read().split()

print("Part 1:", next_bus(int(start), line))
print("Part 2:", lineup(line))
