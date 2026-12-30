# Fifty copies of one Intcode program act as computers on a network, sending
# packets to each other. Give each one turn at a time: feed it its queued
# packets, or -1, and deliver whatever it sends. Part 1 is the first Y sent to
# address 255. In Part 2 that address keeps only the last packet and passes it to
# computer 0 whenever the whole network goes quiet. Find the first Y it repeats.

from collections import defaultdict

def run(program):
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
            mem[where(1)] = yield None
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

def turn(computer, incoming):
    sent = []
    # -1 means "no post for you"
    for value in incoming or [-1]:
        output = computer.send(value)
        while output is not None:
            sent.append(output)
            output = next(computer)
    return sent

def network(program):
    computers = [run(program) for _ in range(50)]
    queues = [[] for _ in computers]
    unsent = [[] for _ in computers]
    for address, computer in enumerate(computers):
        assert next(computer) is None
        unsent[address] += turn(computer, [address])
    first = stored = previous = None
    quiet = 0
    while True:
        busy = False
        for address, computer in enumerate(computers):
            incoming, queues[address] = queues[address], []
            output = turn(computer, incoming)
            busy = busy or bool(incoming or output)
            unsent[address] += output
            while len(unsent[address]) >= 3:
                # every message is an address followed by two numbers
                to, x, y = unsent[address][:3]
                del unsent[address][:3]
                if to == 255:
                    stored = x, y
                    if first is None:
                        first = y
                else:
                    queues[to] += [x, y]
        quiet = 0 if busy or any(queues) else quiet + 1
        # everyone has gone silent, so wake computer 0 up
        if quiet == 2 and stored:
            if stored[1] == previous:
                return first, previous
            previous = stored[1]
            queues[0] += stored
            quiet = 0

# echo one value back, to check the input and output handshake
echo = run([3, 9, 4, 9, 3, 9, 99, 0, 0, 0])
assert next(echo) is None
assert turn(echo, [7]) == [7]

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

first, repeated = network(program)
print("Part 1:", first)
print("Part 2:", repeated)
