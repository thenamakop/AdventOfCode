# Day 6: Wait For It
#
# Hold the button for some milliseconds to charge a toy boat, then it runs at
# that speed for the rest of the race. Holding for h out of t gets h * (t - h).
#
# Part 1: count the hold times that beat the record, race by race, and multiply
# the counts together. The distances are the same from both ends (holding h or
# t - h), so only the shortest winning hold has to be found.
#
# Part 2: it was one race all along, so glue the digits together and ask again.

from math import prod


def parse(text):
    times, records = (line.split()[1:] for line in text.strip().split("\n"))
    return times, records


def ways_to_win(time, record):
    # count up to the first hold that wins
    hold = 0
    while hold * (time - hold) <= record:
        hold += 1
    # everything from there to the mirror image of it wins too
    return time - 2 * hold + 1


def margin(times, records):
    return prod(ways_to_win(int(t), int(r)) for t, r in zip(times, records))


def one_race(times, records):
    return ways_to_win(int("".join(times)), int("".join(records)))


example = """
Time:      7  15   30
Distance:  9  40  200
"""

assert margin(*parse(example)) == 288
assert one_race(*parse(example)) == 71503

with open("input.txt") as f:
    times, records = parse(f.read())

print("Part 1:", margin(times, records))
print("Part 2:", one_race(times, records))
