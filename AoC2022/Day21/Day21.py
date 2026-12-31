# Day 21: Monkey Math
#
# Every monkey either shouts a number or combines what two other monkeys shout.
# We want the number that "root" ends up with.
#
# Part 1: ask root for its number. If it needs other monkeys, ask them first,
# and so on all the way down until we reach plain numbers.
#
# Part 2: root now wants its two sides to be equal, and humn is us. Only one side
# ever depends on humn, so work out the other side as normal. That is our target.
# Then walk down towards humn, undoing one sum at a time.


def parse(text):
    return dict(line.split(": ") for line in text.strip().split("\n"))


def calc(a, sign, b):
    if sign == "+":
        return a + b
    if sign == "-":
        return a - b
    if sign == "*":
        return a * b
    # all the divisions in this puzzle come out even, so stay with whole numbers
    return a // b


def shout(monkeys, name):
    job = monkeys[name].split()
    if len(job) == 1:
        return int(job[0])
    left, sign, right = job
    return calc(shout(monkeys, left), sign, shout(monkeys, right))


def needs_human(monkeys, name):
    # does this monkey's number depend on what we shout?
    if name == "humn":
        return True
    job = monkeys[name].split()
    return len(job) == 3 and (needs_human(monkeys, job[0]) or needs_human(monkeys, job[2]))


def solve_for(monkeys, name, target):
    if name == "humn":
        return target

    left, sign, right = monkeys[name].split()
    if needs_human(monkeys, left):
        # unknown <sign> known = target
        known = shout(monkeys, right)
        undo = {"+": "-", "-": "+", "*": "/", "/": "*"}[sign]
        return solve_for(monkeys, left, calc(target, undo, known))

    # known <sign> unknown = target
    known = shout(monkeys, left)
    if sign == "+":
        target = target - known
    elif sign == "*":
        target = target // known
    elif sign == "-":
        target = known - target
    else:
        target = known // target
    return solve_for(monkeys, right, target)


def our_number(monkeys):
    left, _, right = monkeys["root"].split()
    # keep the side with us in it on the left
    if needs_human(monkeys, right):
        left, right = right, left
    answer = solve_for(monkeys, left, shout(monkeys, right))

    # shout it for real and make sure the two sides do match
    tried = dict(monkeys, humn=str(answer))
    assert shout(tried, left) == shout(tried, right)
    return answer


example = parse("""
root: pppw + sjmn
dbpl: 5
cczh: sllz + lgvd
zczc: 2
ptdq: humn - dvpt
dvpt: 3
lfqf: 4
humn: 5
ljgn: 2
sjmn: drzm * dbpl
sllz: 4
pppw: cczh / lfqf
lgvd: ljgn * ptdq
drzm: hmdt - zczc
hmdt: 32
""")

assert shout(example, "root") == 152
assert our_number(example) == 301

with open("input.txt") as f:
    monkeys = parse(f.read())

print("Part 1:", shout(monkeys, "root"))
print("Part 2:", our_number(monkeys))
