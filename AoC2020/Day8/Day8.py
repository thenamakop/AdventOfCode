# A tiny boot program with three instructions gets stuck in a loop. Part 1 runs
# it until a line repeats and reads the accumulator. Part 2 says one jmp or nop
# is wrong: swap each in turn and keep the run that falls off the end.

def parse(text):
    return [(op, int(value)) for op, value in (line.split() for line in text.strip().split("\n"))]

def run(code):
    at = total = 0
    seen = set()
    # stop when we run off the end or revisit a line
    while at < len(code) and at not in seen:
        seen.add(at)
        op, value = code[at]
        if op == "acc":
            total += value
        at += value if op == "jmp" else 1
    return total, at >= len(code)

def repaired(code):
    other = {"jmp": "nop", "nop": "jmp"}
    for i, (op, value) in enumerate(code):
        if op in other:
            # flip just this one line and see if the program now finishes
            total, ended = run(code[:i] + [(other[op], value)] + code[i + 1:])
            if ended:
                return total

example = parse("""
nop +0
acc +1
jmp +4
acc +3
jmp -3
acc -99
acc +1
jmp -4
acc +6
""")
assert run(example) == (5, False)
assert repaired(example) == 8

with open("input.txt") as f:
    code = parse(f.read())

print("Part 1:", run(code)[0])
print("Part 2:", repaired(code))
