# An Intcode program drives a robot that paints a hull. It reads the colour under
# it, says what colour to paint and which way to turn, then steps forward. Keep
# the painted panels in a dict, so part 1 is just how many keys it ends up with.
# Part 2 starts it on a white panel instead, and the paint spells out letters.

from collections import defaultdict

def run(program, camera):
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
            mem[where(1)] = camera()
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

def paint(brain, start):
    panels = {}
    x = y = 0
    dx, dy = 0, -1
    # the colour of the panel we start on
    under = start
    outputs = brain(lambda: panels.get((x, y), under))
    for colour in outputs:
        # paint the square, then turn and move forward one
        panels[x, y] = colour
        under = 0  # only the very first panel can be white before painting
        if next(outputs):
            dx, dy = -dy, dx
        else:
            dx, dy = dy, -dx
        x, y = x + dx, y + dy
    return panels

def picture(panels):
    white = {spot for spot, colour in panels.items() if colour}
    xs, ys = zip(*white)
    return ["".join("#" if (x, y) in white else " " for x in range(min(xs), max(xs) + 1))
            for y in range(min(ys), max(ys) + 1)]

moves = [1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
assert len(paint(lambda camera: iter(moves), 0)) == 6

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

def robot(camera):
    return run(program, camera)

print("Part 1:", len(paint(robot, 0)))
print("Part 2:")
print("\n".join(picture(paint(robot, 1))))
