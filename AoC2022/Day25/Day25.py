# Day 25: Full of Hot Air
#
# Fuel amounts are written in base 5, except the digits are 2 1 0 - = where
# "-" means minus one and "=" means minus two. Add them all up and write the
# total back the same funny way.
#
# Reading is normal place values. Writing is the fiddly bit: when a digit would
# be 3 or 4, write it as -2 or -1 instead and carry one to the next place.

DIGITS = {"2": 2, "1": 1, "0": 0, "-": -1, "=": -2}


def to_number(snafu):
    total = 0
    for char in snafu:
        total = total * 5 + DIGITS[char]
    return total


def to_snafu(number):
    out = ""
    while number:
        # shifting by 2 turns the digits -2..2 into an ordinary 0..4
        number, digit = divmod(number + 2, 5)
        out = "=-012"[digit] + out
    return out or "0"


def console(text):
    return to_snafu(sum(to_number(line) for line in text.split()))


example = """
1=-0-2
12111
2=0=
21
2=01
111
20012
112
1=-1=
1-12
12
1=
122
"""

assert to_number("1121-1110-1=0") == 314159265
assert to_snafu(2022) == "1=11-2"
assert console(example) == "2=-1=0"

with open("input.txt") as f:
    fuel = f.read()

# no part 2 puzzle on day 25, it is a free star once all the others are done
print("Part 1:", console(fuel))
