# Day 19: Aplenty
#
# Machine parts have four ratings (x, m, a, s). Named workflows of rules pass each
# part around until it is accepted (A) or rejected (R).
#
# Part 1: just walk every part through the workflows, starting at "in", and add
# up the ratings of the ones that end at A.
#
# Part 2: there are far too many possible parts to try, so send a whole block of
# them through at once: a lowest and highest value for each letter. A rule cuts
# the block in two, the bit that fits jumps away and the rest carries on.


def parse(text):
    top, bottom = text.strip().split("\n\n")

    flows = {}
    for line in top.split("\n"):
        name, rest = line.rstrip("}").split("{")
        *rules, fallback = rest.split(",")
        checks = []
        for rule in rules:
            # "a<2006:qkq" is letter, sign, number, where to go
            condition, target = rule.split(":")
            checks.append((condition[0], condition[1], int(condition[2:]), target))
        flows[name] = (checks, fallback)

    parts = []
    for line in bottom.split("\n"):
        pairs = [pair.split("=") for pair in line.strip("{}").split(",")]
        parts.append({letter: int(value) for letter, value in pairs})
    return flows, parts


def accepted(flows, part):
    name = "in"
    while name not in ("A", "R"):
        checks, fallback = flows[name]
        # the first rule that fits wins, otherwise the last entry
        name = fallback
        for letter, sign, number, target in checks:
            value = part[letter]
            if (value < number) if sign == "<" else (value > number):
                name = target
                break
    return name == "A"


def total_accepted(flows, parts):
    return sum(sum(part.values()) for part in parts if accepted(flows, part))


def count_accepted(flows, name, ranges):
    if name == "R":
        return 0
    if name == "A":
        # multiply how many values each letter still has
        size = 1
        for low, high in ranges.values():
            size *= high - low + 1
        return size

    checks, fallback = flows[name]
    total = 0
    for letter, sign, number, target in checks:
        low, high = ranges[letter]
        if sign == "<":
            fits, rest = (low, min(high, number - 1)), (max(low, number), high)
        else:
            fits, rest = (max(low, number + 1), high), (low, min(high, number))
        # a piece is empty when its bottom ends up above its top
        if fits[0] <= fits[1]:
            total += count_accepted(flows, target, {**ranges, letter: fits})
        if rest[0] > rest[1]:
            return total
        ranges = {**ranges, letter: rest}
    return total + count_accepted(flows, fallback, ranges)


# every rating can be anything from 1 to 4000
EVERYTHING = {letter: (1, 4000) for letter in "xmas"}

example = """
px{a<2006:qkq,m>2090:A,rfg}
pv{a>1716:R,A}
lnx{m>1548:A,A}
rfg{s<537:gd,x>2440:R,A}
qs{s>3448:A,lnx}
qkq{x<1416:A,crn}
crn{x>2662:A,R}
in{s<1351:px,qqz}
qqz{s>2770:qs,m<1801:hdj,R}
gd{a>3333:R,R}
hdj{m>838:A,pv}

{x=787,m=2655,a=1222,s=2876}
{x=1679,m=44,a=2067,s=496}
{x=2036,m=264,a=79,s=2244}
{x=2461,m=1339,a=466,s=291}
{x=2127,m=1623,a=2188,s=1013}
"""

assert total_accepted(*parse(example)) == 19114
assert count_accepted(parse(example)[0], "in", EVERYTHING) == 167409079868000

with open("input.txt") as f:
    flows, parts = parse(f.read())

print("Part 1:", total_accepted(flows, parts))
print("Part 2:", count_accepted(flows, "in", EVERYTHING))
