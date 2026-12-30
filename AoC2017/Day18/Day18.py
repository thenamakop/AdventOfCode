# A tiny assembly language, with registers in a dict and one branch per
# instruction. Part 1 reads snd as playing a sound and stops at the first rcv
# that actually fires.
# Part 2 reads them as messages between two copies: run each until it waits on
# an empty queue, take turns, and stop when neither can move.

from collections import defaultdict, deque

def recovered(code):
    reg = defaultdict(int)
    value = lambda x: reg[x] if x.isalpha() else int(x)
    at = last = 0
    while 0 <= at < len(code):
        op, x, *y = code[at].split()
        # remember the last sound played
        if op == "snd":
            last = value(x)
        elif op == "set":
            reg[x] = value(y[0])
        elif op == "add":
            reg[x] += value(y[0])
        elif op == "mul":
            reg[x] *= value(y[0])
        elif op == "mod":
            reg[x] %= value(y[0])
        elif op == "rcv" and value(x):
            return last
        elif op == "jgz" and value(x) > 0:
            at += value(y[0])
            continue
        at += 1

example = """set a 1
add a 2
mul a a
mod a 5
snd a
set a 0
rcv a
jgz a -1
set a 1
jgz a -2"""
assert recovered(example.split("\n")) == 4

def times_sent(code):
    regs = [defaultdict(int, p=0), defaultdict(int, p=1)]
    queues = [deque(), deque()]
    at = [0, 0]
    sent = [0, 0]

    def run(me):
        reg = regs[me]
        value = lambda x: reg[x] if x.isalpha() else int(x)
        moved = False
        while 0 <= at[me] < len(code):
            op, x, *y = code[at[me]].split()
            jump = 1
            if op == "snd":
                # post the number to the other program
                queues[1 - me].append(value(x))
                sent[me] += 1
            elif op == "set":
                reg[x] = value(y[0])
            elif op == "add":
                reg[x] += value(y[0])
            elif op == "mul":
                reg[x] *= value(y[0])
            elif op == "mod":
                reg[x] %= value(y[0])
            # wait here if nothing has arrived yet
            elif op == "rcv":
                if not queues[me]:
                    break
                reg[x] = queues[me].popleft()
            elif op == "jgz" and value(x) > 0:
                jump = value(y[0])
            at[me] += jump
            moved = True
        return moved

    # take turns until both programs are stuck
    while run(0) | run(1):
        pass
    return sent[1]

assert times_sent("snd 1\nsnd 2\nsnd p\nrcv a\nrcv b\nrcv c\nrcv d".split("\n")) == 3

with open("input.txt") as f:
    code = f.read().strip().split("\n")

print("Part 1:", recovered(code))
print("Part 2:", times_sent(code))
