# Train tickets list numbers but not which field each one is. Part 1 adds up every
# number on the nearby tickets that no field rule allows. Part 2 drops those
# tickets, lists which fields fit each column, then keeps settling any column
# with only one field left, and multiplies your six "departure" values.

import re
from math import prod

def parse(text):
    top, mine, nearby = text.strip().split("\n\n")
    rules = {}
    for line in top.splitlines():
        name, ranges = line.split(": ")
        a, b, c, d = map(int, re.findall(r"\d+", ranges))
        rules[name] = set(range(a, b + 1)) | set(range(c, d + 1))
    tickets = [[int(n) for n in line.split(",")] for line in nearby.splitlines()[1:]]
    return rules, [int(n) for n in mine.splitlines()[1].split(",")], tickets

def error_rate(text):
    rules, _, tickets = parse(text)
    allowed = set().union(*rules.values())
    # add up numbers that could not belong to any field
    return sum(n for ticket in tickets for n in ticket if n not in allowed)

def columns(text):
    rules, _, tickets = parse(text)
    allowed = set().union(*rules.values())
    # throw away the broken tickets
    good = [ticket for ticket in tickets if allowed.issuperset(ticket)]
    fits = [{name for name, ok in rules.items() if ok.issuperset(column)} for column in zip(*good)]
    found = {}
    while len(found) < len(fits):
        for i, names in enumerate(fits):
            # only one field still fits this column, so lock it in
            left = names - found.keys()
            if len(left) == 1:
                found[left.pop()] = i
    return found

def departures(text):
    mine = parse(text)[1]
    return prod(mine[i] for name, i in columns(text).items() if name.startswith("departure"))

first = """class: 1-3 or 5-7
row: 6-11 or 33-44
seat: 13-40 or 45-50

your ticket:
7,1,14

nearby tickets:
7,3,47
40,4,50
55,2,20
38,6,12"""
second = """class: 0-1 or 4-19
row: 0-5 or 8-19
seat: 0-13 or 16-19

your ticket:
11,12,13

nearby tickets:
3,9,18
15,1,5
5,14,9"""
assert error_rate(first) == 71
assert columns(second) == {"row": 0, "class": 1, "seat": 2}

with open("input.txt") as f:
    notes = f.read()

print("Part 1:", error_rate(notes))
print("Part 2:", departures(notes))
