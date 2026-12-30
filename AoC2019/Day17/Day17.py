# An Intcode program prints a camera view of some scaffolding with a robot on it.
# Part 1 finds the crossings, cells with scaffold on all four sides, and sums x*y.
# Part 2 has the robot walk the whole thing using a main routine that calls three
# smaller ones, each line at most 20 characters. Going straight through every
# crossing gives the full path, then try prefixes as routines, backing up when
# the rest of the path cannot be covered.

from collections import defaultdict

HEADINGS = [(0, -1), (1, 0), (0, 1), (-1, 0)]

def run(program, inputs=()):
    mem = defaultdict(int, enumerate(program))
    inputs = iter(inputs)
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
            mem[where(1)] = next(inputs)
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

def scaffold(view):
    return {(x, y): mark
            for y, row in enumerate(view)
            for x, mark in enumerate(row) if mark in "#^>v<"}

def alignment(view):
    cells = scaffold(view)
    # crossings are pieces with scaffold on all four sides
    return sum(x * y for x, y in cells
               if all((x + dx, y + dy) in cells for dx, dy in HEADINGS))

def walk(view):
    cells = scaffold(view)
    x, y, mark = next((x, y, mark) for (x, y), mark in cells.items() if mark != "#")
    heading = "^>v<".index(mark)
    moves = []
    while True:
        # turn whichever way the path goes, then walk to the end of it
        for turn, letter in ((1, "R"), (-1, "L")):
            side = (heading + turn) % 4
            dx, dy = HEADINGS[side]
            if (x + dx, y + dy) in cells:
                break
        else:
            return moves
        heading = side
        length = 0
        # go straight as far as the path lasts, counting squares
        while (x + dx, y + dy) in cells:
            x, y = x + dx, y + dy
            length += 1
        moves.append(f"{letter},{length}")

def compress(moves, routines=(), main=()):
    if len(",".join(main)) > 20:
        return None
    if not moves:
        return list(main), list(routines)
    # does the rest of the path start with a routine we already have?
    for name, routine in zip("ABC", routines):
        if moves[:len(routine)] == list(routine):
            found = compress(moves[len(routine):], routines, main + (name,))
            if found:
                return found
    if len(routines) < 3:
        for size in range(1, len(moves) + 1):
            routine = tuple(moves[:size])
            if len(",".join(routine)) > 20:
                break
            name = "ABC"[len(routines)]
            found = compress(moves[size:], routines + (routine,), main + (name,))
            if found:
                return found
    return None

assert alignment(["..#..........",
                  "..#..........",
                  "#######...###",
                  "#.#...#...#.#",
                  "#############",
                  "..#...#...#..",
                  "..#####...^.."]) == 76

example = ["#######...#####",
           "#.....#...#...#",
           "#.....#...#...#",
           "......#...#...#",
           "......#...###.#",
           "......#.....#.#",
           "^########...#.#",
           "......#.#...#.#",
           "......#########",
           "........#...#..",
           "....#########..",
           "....#...#......",
           "....#...#......",
           "....#...#......",
           "....#####......"]
assert ",".join(walk(example)) == "R,8,R,8,R,4,R,4,R,8,L,6,L,2,R,4,R,4,R,8,R,8,R,8,L,6,L,2"
assert compress(walk(example))

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

view = "".join(map(chr, run(program))).split()
print("Part 1:", alignment(view))

main, routines = compress(walk(view))
while len(routines) < 3:
    routines.append(())
lines = [",".join(main)] + [",".join(routine) for routine in routines] + ["n"]
for line in lines:
    print(" ", line)
typed = "".join(line + "\n" for line in lines)
*_, dust = run([2] + program[1:], map(ord, typed))
assert dust > 127
print("Part 2:", dust)
