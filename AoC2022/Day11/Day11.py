# Monkeys pass items around. Each one changes the item's worry number, tests if
# it divides by something, and throws it to one of two others. Count who handles
# the most items and multiply the top two counts.
# Part 1 divides worry by 3 each time, over 20 rounds. Part 2 doesn't, over
# 10000 rounds, so the numbers would explode. Only divisibility matters, so keep
# the remainder after dividing by all the test numbers multiplied together.

import math
import re

def parse(text):
    monkeys = []
    for block in text.strip().split("\n\n"):
        lines = block.split("\n")
        items = list(map(int, re.findall(r"\d+", lines[1])))
        # the sum looks like "old * 19": a sign, then a number or "old"
        sign, value = lines[2].split()[-2:]
        # the last three lines each end in a number
        test, yes, no = (int(line.split()[-1]) for line in lines[3:])
        monkeys.append((items, sign, value, test, yes, no))
    return monkeys

def business(monkeys, rounds, relief):
    # copy the item lists so the next run starts fresh
    held = [list(monkey[0]) for monkey in monkeys]
    counts = [0] * len(monkeys)
    # every monkey's test still comes out the same on the remainder by this
    modulus = math.prod(monkey[3] for monkey in monkeys)

    for _ in range(rounds):
        for i, (_, sign, value, test, yes, no) in enumerate(monkeys):
            for old in held[i]:
                other = old if value == "old" else int(value)
                new = old * other if sign == "*" else old + other
                # shrinking before a divide by 3 would change the result,
                # so only take the remainder when there is no divide
                new = new // 3 if relief == 3 else new % modulus
                held[yes if new % test == 0 else no].append(new)
            counts[i] += len(held[i])
            held[i] = []

    # the two busiest monkeys, multiplied together
    first, second = sorted(counts)[-2:]
    return first * second

example = """Monkey 0:
  Starting items: 79, 98
  Operation: new = old * 19
  Test: divisible by 23
    If true: throw to monkey 2
    If false: throw to monkey 3

Monkey 1:
  Starting items: 54, 65, 75, 74
  Operation: new = old + 6
  Test: divisible by 19
    If true: throw to monkey 2
    If false: throw to monkey 0

Monkey 2:
  Starting items: 79, 60, 97
  Operation: new = old * old
  Test: divisible by 13
    If true: throw to monkey 1
    If false: throw to monkey 3

Monkey 3:
  Starting items: 74
  Operation: new = old + 3
  Test: divisible by 17
    If true: throw to monkey 0
    If false: throw to monkey 1"""
assert business(parse(example), 20, 3) == 10605
assert business(parse(example), 10000, 1) == 2713310158

with open("input.txt") as f:
    monkeys = parse(f.read())

print("Part 1:", business(monkeys, 20, 3))
print("Part 2:", business(monkeys, 10000, 1))
