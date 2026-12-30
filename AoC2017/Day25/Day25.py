# Build the Turing machine in the blueprint and count the 1s on the tape after
# the given number of steps. Only the last word of each line matters and every
# state is nine lines, which makes reading it easy.
# Only the slots holding a 1 are stored.

def parse(text):
    lines = [line for line in text.split("\n") if line.strip()]
    words = [line.split()[-1].strip(".:") for line in lines]
    rules = {}
    for i in range(2, len(words), 9):
        state = words[i]
        # what to do when this state reads a 0 or a 1
        for value, j in ((0, i + 2), (1, i + 6)):
            write, move, after = words[j:j + 3]
            rules[state, value] = (int(write), 1 if move == "right" else -1, after)
    return words[0], int(lines[1].split()[-2]), rules

def checksum(state, steps, rules):
    ones = set()
    at = 0
    for _ in range(steps):
        # follow the rule: write, step left or right, switch state
        write, move, state = rules[state, at in ones]
        if write:
            ones.add(at)
        else:
            ones.discard(at)
        at += move
    return len(ones)

example = """Begin in state A.
Perform a diagnostic checksum after 6 steps.

In state A:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state B.
  If the current value is 1:
    - Write the value 0.
    - Move one slot to the left.
    - Continue with state B.

In state B:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the left.
    - Continue with state A.
  If the current value is 1:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state A."""
assert checksum(*parse(example)) == 3

with open("input.txt") as f:
    machine = parse(f.read())

print("Part 1:", checksum(*machine))
