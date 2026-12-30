# Run the register instructions in order, all starting at 0, looking the
# comparisons up in the operator module.
# Part 2 wants the highest value ever held, so track that while running instead
# of only checking at the end.

import operator
from collections import defaultdict

tests = {">": operator.gt, "<": operator.lt, ">=": operator.ge,
         "<=": operator.le, "==": operator.eq, "!=": operator.ne}

def run(lines):
    regs = defaultdict(int)
    peak = 0
    for line in lines:
        # each line: which number to change, how, and when
        name, way, amount, _, other, test, limit = line.split()
        # only do the change if the condition on the line is true
        if tests[test](regs[other], int(limit)):
            regs[name] += int(amount) if way == "inc" else -int(amount)
            peak = max(peak, regs[name])
    return max(regs.values()), peak

example = ["b inc 5 if a > 1", "a inc 1 if b < 5",
           "c dec -10 if a >= 1", "c inc -20 if c == 10"]
assert run(example) == (1, 10)

with open("input.txt") as f:
    final, peak = run(f.read().splitlines())

print("Part 1:", final)
print("Part 2:", peak)
