# Day 19: Not Enough Minerals
#
# Robots dig up ore, clay and obsidian, which pay for more robots, and the last
# kind of robot cracks geodes. We build at most one robot a minute and want the
# most geodes before time is up.
#
# Part 1: instead of deciding minute by minute, only decide which robot to build
# next, then skip straight to the minute we can afford it. Try every choice, but
# give up on a plan early when it cannot possibly beat the best one found. The
# answer adds up blueprint number times its best score.
#
# Part 2: the same search with 32 minutes, but only for the first three
# blueprints, and their best scores get multiplied together.

import re


def parse(text):
    plans = []
    for line in text.strip().split("\n"):
        number, ore, clay, ob_ore, ob_clay, geo_ore, geo_ob = map(int, re.findall(r"\d+", line))
        # what each robot costs, as (ore, clay, obsidian)
        costs = [(ore, 0, 0), (clay, 0, 0), (ob_ore, ob_clay, 0), (geo_ore, 0, geo_ob)]
        plans.append((number, costs))
    return plans


def most_geodes(costs, minutes):
    # no point owning more diggers than we could ever spend in one minute
    enough = [max(c[i] for c in costs) for i in range(3)]
    best = 0

    def search(left, robots, stock, geodes):
        nonlocal best
        best = max(best, geodes)

        # dream case: a brand new geode robot every single minute from now on
        if geodes + left * (left - 1) // 2 <= best:
            return

        # geode robot first, so a good score shows up early and cuts more
        for kind in (3, 2, 1, 0):
            if kind < 3 and robots[kind] >= enough[kind]:
                continue

            wait = 0
            for need, have, rate in zip(costs[kind], stock, robots):
                if need > have:
                    if rate == 0:
                        # nothing is digging that material yet
                        break
                    wait = max(wait, (need - have + rate - 1) // rate)
            else:
                # one extra minute for the factory to build it
                after = left - wait - 1
                if after <= 0:
                    continue
                new_stock = [have + rate * (wait + 1) - need
                             for need, have, rate in zip(costs[kind], stock, robots)]
                if kind == 3:
                    # count everything this geode robot will ever crack right now
                    search(after, robots, new_stock, geodes + after)
                else:
                    more = list(robots)
                    more[kind] += 1
                    search(after, more, new_stock, geodes)

    search(minutes, [1, 0, 0], [0, 0, 0], 0)
    return best


def quality(plans):
    return sum(number * most_geodes(costs, 24) for number, costs in plans)


def first_three(plans):
    total = 1
    for number, costs in plans[:3]:
        total *= most_geodes(costs, 32)
    return total


example = parse("""
Blueprint 1: Each ore robot costs 4 ore. Each clay robot costs 2 ore. Each obsidian robot costs 3 ore and 14 clay. Each geode robot costs 2 ore and 7 obsidian.
Blueprint 2: Each ore robot costs 2 ore. Each clay robot costs 3 ore. Each obsidian robot costs 3 ore and 8 clay. Each geode robot costs 3 ore and 12 obsidian.
""")

assert quality(example) == 33
# the puzzle says 56 and 62 for these two in 32 minutes
assert first_three(example) == 56 * 62

with open("input.txt") as f:
    plans = parse(f.read())

print("Part 1:", quality(plans))
print("Part 2:", first_three(plans))
