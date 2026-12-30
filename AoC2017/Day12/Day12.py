# Programs are joined by pipes; find who can talk to program 0 by flooding out
# from it.
# Part 2 counts the groups: keep starting a new flood from any program not
# reached yet.

def parse(text):
    pipes = {}
    for line in text.strip().split("\n"):
        left, right = line.split(" <-> ")
        # list who each program is connected to
        pipes[int(left)] = [int(n) for n in right.split(", ")]
    return pipes

def group(pipes, start):
    seen = {start}
    todo = [start]
    while todo:
        # visit everyone connected to someone we have already reached
        for other in pipes[todo.pop()]:
            if other not in seen:
                seen.add(other)
                todo.append(other)
    return seen

example = parse("""0 <-> 2
1 <-> 1
2 <-> 0, 3, 4
3 <-> 2, 4
4 <-> 2, 3, 6
5 <-> 6
6 <-> 4, 5""")
assert len(group(example, 0)) == 6

def count(pipes):
    left = set(pipes)
    groups = 0
    # each time round wipes out one whole group
    while left:
        left -= group(pipes, left.pop())
        groups += 1
    return groups

assert count(example) == 2

with open("input.txt") as f:
    pipes = parse(f.read())

print("Part 1:", len(group(pipes, 0)))
print("Part 2:", count(pipes))
