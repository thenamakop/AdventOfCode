# A scrambled logbook of when each night guard dozed off and woke up. Sorting the
# lines puts them in time order, then for every guard count how often they were
# asleep on each minute of the midnight hour.
# Part 1 picks the guard who slept most and their sleepiest minute, part 2 the
# guard and minute pair with the single highest count.

import re
from collections import Counter, defaultdict

def sleep_log(lines):
    asleep = defaultdict(Counter)
    # the date comes first, so sorting puts the diary in order
    for line in sorted(lines):
        minute = int(line[15:17])
        if "Guard" in line:
            guard = int(re.search(r"#(\d+)", line)[1])
        elif "falls" in line:
            start = minute
        else:
            # add one for every minute he was asleep
            asleep[guard].update(range(start, minute))
    return asleep

def answer(asleep, guard):
    # guard number times their sleepiest minute
    return guard * asleep[guard].most_common(1)[0][0]

def sleepiest(asleep):
    # first pick: whoever slept the most in total
    return answer(asleep, max(asleep, key=lambda g: sum(asleep[g].values())))

def most_regular(asleep):
    dozers = [g for g in asleep if asleep[g]]
    return answer(asleep, max(dozers, key=lambda g: max(asleep[g].values())))

example = """[1518-11-01 00:00] Guard #10 begins shift
[1518-11-01 00:05] falls asleep
[1518-11-01 00:25] wakes up
[1518-11-01 00:30] falls asleep
[1518-11-01 00:55] wakes up
[1518-11-01 23:58] Guard #99 begins shift
[1518-11-02 00:40] falls asleep
[1518-11-02 00:50] wakes up
[1518-11-03 00:05] Guard #10 begins shift
[1518-11-03 00:24] falls asleep
[1518-11-03 00:29] wakes up
[1518-11-04 00:02] Guard #99 begins shift
[1518-11-04 00:36] falls asleep
[1518-11-04 00:46] wakes up
[1518-11-05 00:03] Guard #99 begins shift
[1518-11-05 00:45] falls asleep
[1518-11-05 00:55] wakes up"""
example = sleep_log(example.split("\n")[::-1])
assert sleepiest(example) == 240
assert most_regular(example) == 4455

with open("input.txt") as f:
    asleep = sleep_log(f.read().splitlines())

print("Part 1:", sleepiest(asleep))
print("Part 2:", most_regular(asleep))
