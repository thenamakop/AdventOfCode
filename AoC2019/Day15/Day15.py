# An Intcode program drives a droid around a maze we cannot see: send it a
# direction and it says wall, moved, or found the oxygen system. Walk the whole
# maze depth first, stepping back when stuck, to build a map. Part 1 is a breadth
# first search from the start to the oxygen. Part 2 asks how long oxygen takes
# to fill everything, which is the furthest distance from the oxygen system.

from collections import defaultdict

MOVES = {1: (0, -1), 2: (0, 1), 3: (-1, 0), 4: (1, 0)}
BACK = {1: 2, 2: 1, 3: 4, 4: 3}

def run(program, read_input):
    mem = defaultdict(int, enumerate(program))
    at = base = 0
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # work out which memory slot a value lives in
        def where(n):
            mode = mem[at] // 10 ** (n + 1) % 10
            if mode == 1:
                return at + n
            return mem[at + n] + (base if mode == 2 else 0)

        def read(n):
            return mem[where(n)]

        if op == 3:
            mem[where(1)] = read_input()
            at += 2
        elif op == 4:
            value = read(1)
            at += 2
            yield value
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
        elif op == 9:
            base += read(1)
            at += 2
        else:
            # everything else takes two values: add, multiply or compare
            a, b = read(1), read(2)
            if op == 1:
                result = a + b
            elif op == 2:
                result = a * b
            elif op == 7:
                result = int(a < b)
            else:
                assert op == 8
                result = int(a == b)
            mem[where(3)] = result
            at += 4

def explore(program):
    command = 0
    replies = run(program, lambda: command)

    def send(move):
        nonlocal command
        command = move
        return next(replies)

    place = (0, 0)
    open_cells = {place}
    walls = set()
    oxygen = None
    trail = []
    while True:
        # try each direction we haven't looked at yet
        for move, (dx, dy) in MOVES.items():
            ahead = place[0] + dx, place[1] + dy
            if ahead in open_cells or ahead in walls:
                continue
            reply = send(move)
            # 0 means we bumped a wall, 2 means we found the oxygen
            if reply == 0:
                walls.add(ahead)
                continue
            if reply == 2:
                oxygen = ahead
            open_cells.add(ahead)
            trail.append((move, place))
            place = ahead
            break
        else:
            if not trail:
                return open_cells, oxygen
            # dead end: walk back the way we came
            move, place = trail.pop()
            send(BACK[move])

def distances(open_cells, start):
    steps = {start: 0}
    queue = [start]
    for x, y in queue:
        for dx, dy in MOVES.values():
            ahead = x + dx, y + dy
            if ahead in open_cells and ahead not in steps:
                steps[ahead] = steps[x, y] + 1
                queue.append(ahead)
    return steps

def cells(drawing):
    return {(x, y): mark
            for y, row in enumerate(drawing)
            for x, mark in enumerate(row) if mark in ".DO"}

first = cells([" ## ",
               "#..#",
               "D.# ",
               " #  "])
assert distances(first, (1, 1))[0, 2] == 2

second = cells([" ##   ",
                "#..## ",
                "#.#..#",
                "#.O.# ",
                " ###  "])
assert max(distances(second, (2, 3)).values()) == 4

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

open_cells, oxygen = explore(program)
print("Part 1:", distances(open_cells, (0, 0))[oxygen])
print("Part 2:", max(distances(open_cells, oxygen).values()))
