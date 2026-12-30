# Five copies of the Intcode computer wired in a chain. Each is told a phase
# number once, then turns an incoming signal into an outgoing one, and we want
# the order of phases that gives the biggest final signal. Try all 120 orders.
# Part 2 loops the last output back to the first amplifier. Writing the computer
# as a generator lets each copy pause after an output and carry on later.

from collections import deque
from itertools import permutations

def run(program, inbox):
    mem = list(program)
    at = 0
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # fetch a value, either the number itself or what is at that address
        def read(n):
            x = mem[at + n]
            return x if mem[at] // 10 ** (n + 1) % 10 else mem[x]

        if op == 3:
            mem[mem[at + 1]] = inbox.popleft()
            at += 2
        elif op == 4:
            value = read(1)
            at += 2
            # pause here and hand the number to the next amplifier
            yield value
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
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
            mem[mem[at + 3]] = result
            at += 4

def thrust(program, phases):
    inboxes = [deque([phase]) for phase in phases]
    amps = [run(program, inbox) for inbox in inboxes]
    signal = 0
    while True:
        for amp, inbox in zip(amps, inboxes):
            # pass the signal down the line, round and round until they all stop
            inbox.append(signal)
            out = next(amp, None)
            if out is None:
                return signal
            signal = out

def best(program, phases):
    # try all the orders and keep the strongest signal
    return max(thrust(program, order) for order in permutations(phases))

def parse(text):
    return [int(x) for x in text.split(",")]

assert best(parse("3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0"), range(5)) == 43210
assert best(parse("3,23,3,24,1002,24,10,24,1002,23,-1,23,101,5,23,23,1,24,23,23,"
                  "4,23,99,0,0"), range(5)) == 54321
assert best(parse("3,31,3,32,1002,32,10,32,1001,31,-2,31,1007,31,0,33,1002,33,7,33,"
                  "1,33,31,31,1,32,31,31,4,31,99,0,0,0"), range(5)) == 65210
assert best(parse("3,26,1001,26,-4,26,3,27,1002,27,2,27,1,27,26,27,4,27,1001,28,-1,"
                  "28,1005,28,6,99,0,0,5"), range(5, 10)) == 139629729
assert best(parse("3,52,1001,52,-5,52,3,53,1,52,56,54,1007,54,5,55,1005,55,26,1001,"
                  "54,-5,54,1105,1,12,1,53,54,53,1008,54,0,55,1001,55,1,55,2,53,55,"
                  "53,4,53,1001,56,-1,56,1005,56,6,99,0,0,0,0,10"), range(5, 10)) == 18216

with open("input.txt") as f:
    program = parse(f.read())

print("Part 1:", best(program, range(5)))
print("Part 2:", best(program, range(5, 10)))
