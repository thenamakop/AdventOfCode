# Flood out from a program along the pipes to collect everyone it can reach.
# Part 1 is the size of the group around 0. For part 2, keep starting a new
# flood from any program not seen yet and count how many floods it takes.

def parse(text):
    pipes = {}
    for line in text.strip().split("\n"):
        left, right = line.split(" <-> ")
        pipes[int(left)] = [int(n) for n in right.split(", ")]
    return pipes

def group(pipes, start):
    seen = {start}
    todo = [start]
    while todo:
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
    while left:
        left -= group(pipes, left.pop())
        groups += 1
    return groups

assert count(example) == 2

with open("input.txt") as f:
    pipes = parse(f.read())

print("Part 1:", len(group(pipes, 0)))
print("Part 2:", count(pipes))
