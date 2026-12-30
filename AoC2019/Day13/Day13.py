# An Intcode program that is a brick breaker game, drawing the screen as triples
# of x, y and tile. Part 1 counts the block tiles once it has drawn everything.
# Part 2 plays it for free by poking 2 into address 0. The joystick is read with
# an input, so always push the paddle towards the ball and it never misses. A
# triple with x of -1 carries the score.

from collections import defaultdict

def run(program, joystick):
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
            mem[where(1)] = joystick()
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

def triples(values):
    values = iter(values)
    return zip(values, values, values)

def screen(outputs):
    return {(x, y): tile for x, y, tile in triples(outputs)}

def play(program):
    tiles = {}
    score = ball = paddle = 0

    def joystick():
        # nudge the paddle towards the ball: -1, 0 or 1
        return (ball > paddle) - (ball < paddle)

    for x, y, tile in triples(run([2] + program[1:], joystick)):
        # a special position that means "this is the score"
        if x == -1:
            score = tile
            continue
        # remember what is drawn on each square, and where the paddle and ball are
        tiles[x, y] = tile
        if tile == 3:
            paddle = x
        elif tile == 4:
            ball = x
    assert 2 not in tiles.values()
    return score

assert screen([1, 2, 3, 6, 5, 4]) == {(1, 2): 3, (6, 5): 4}

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

start = screen(run(program, lambda: 0))
print("Part 1:", list(start.values()).count(2))
print("Part 2:", play(program))
