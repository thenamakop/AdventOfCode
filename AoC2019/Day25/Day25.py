# A text adventure run by an Intcode program: find the airlock password. Rather
# than play by hand, walk every room depth first and pick up each item that is
# safe, trying it on a copy of the machine first since some items end the game.
# The door that keeps sending us back is the weight check. Stand beside it and
# try every set of items until the droid weighs exactly the right amount.

import re
from collections import defaultdict
from copy import copy
from itertools import combinations

BACK = {"north": "south", "south": "north", "east": "west", "west": "east"}

class Droid:
    def __init__(self, program):
        self.mem = defaultdict(int, enumerate(program))
        self.at = self.base = 0
        self.alive = True

    def clone(self):
        other = copy(self)
        other.mem = self.mem.copy()
        return other

    def send(self, line=None, limit=3_000_000):
        # run until the program wants input again, halts, or loops too long
        typed = iter(map(ord, line + "\n" if line else ""))
        mem, output = self.mem, []
        # the mini computer: the last two digits of each instruction say what to do
        for _ in range(limit):
            op = mem[self.at] % 100
            if op == 99:
                break

            # work out which memory slot a value lives in
            def where(n):
                mode = mem[self.at] // 10 ** (n + 1) % 10
                if mode == 1:
                    return self.at + n
                return mem[self.at + n] + (self.base if mode == 2 else 0)

            if op == 3:
                value = next(typed, None)
                if value is None:
                    return "".join(output)
                mem[where(1)] = value
                self.at += 2
            elif op == 4:
                output.append(chr(mem[where(1)]))
                self.at += 2
            elif op in (5, 6):
                jump = (mem[where(1)] != 0) == (op == 5)
                self.at = mem[where(2)] if jump else self.at + 3
            elif op == 9:
                self.base += mem[where(1)]
                self.at += 2
            else:
                # everything else takes two values: add, multiply or compare
                a, b = mem[where(1)], mem[where(2)]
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
                self.at += 4
        self.alive = False
        return "".join(output)

def rooms(text):
    return re.findall(r"== (.+) ==", text)

def listed(text, heading):
    _, found, rest = text.partition(heading + "\n")
    block = rest.split("\n\n")[0] if found else ""
    return [line[2:] for line in block.split("\n") if line.startswith("- ")]

def safe(droid, item, doors):
    # try picking it up on a spare copy first, in case it is a trap
    trial = droid.clone()
    trial.send("take " + item)
    return trial.alive and any(rooms(trial.clone().send(door)) for door in doors)

def explore(droid, text):
    carried, check = [], []
    seen = set()

    def visit(text, path):
        name = rooms(text)[-1]
        seen.add(name)
        doors = listed(text, "Doors here lead:")
        for item in listed(text, "Items here:"):
            if safe(droid, item, doors):
                droid.send("take " + item)
                carried.append(item)
        # visit every room, then step back out
        for door in doors:
            if path and door == BACK[path[-1]]:
                continue
            reply = droid.send(door)
            there = rooms(reply)[-1]
            if there == name:
                check.extend([path, door])  # thrown back by the weight check
                continue
            if there not in seen:
                visit(reply, path + [door])
            droid.send(BACK[door])

    visit(text, [])
    path, door = check
    return carried, path, door

def password(program):
    droid = Droid(program)
    carried, path, floor = explore(droid, droid.send())
    for step in path:
        droid.send(step)
    for item in carried:
        droid.send("drop " + item)
    for size in range(len(carried) + 1):
        # try every bundle of items until the weight is right
        for items in combinations(carried, size):
            for item in items:
                droid.send("take " + item)
            reply = droid.clone().send(floor)
            if "Alert!" not in reply:
                return int(re.search(r"\d+", reply).group())
            for item in items:
                droid.send("drop " + item)

sample = "== Hull Breach ==\nIt is cold.\n\nDoors here lead:\n- north\n- east\n\n"
assert rooms(sample) == ["Hull Breach"]
assert listed(sample, "Doors here lead:") == ["north", "east"]
assert listed(sample, "Items here:") == []

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

print("Password:", password(program))
