# A rock paper scissors strategy guide, one round per line. Each round scores
# the shape you play (1, 2 or 3) plus the result (0 lose, 3 draw, 6 win).
# Number the shapes 0, 1, 2 for rock, paper, scissors. Each shape beats the one
# before it, so the result falls out of the difference, wrapped with % 3.
# Part 2 says X, Y, Z is the result you want, so work out the shape instead.

def parse(text):
    # turn each line into two small numbers: theirs, then the second letter
    return [("ABC".index(line[0]), "XYZ".index(line[-1])) for line in text.split("\n") if line]

def as_shape(rounds):
    total = 0
    for them, me in rounds:
        # 0 means a loss, 1 a draw, 2 a win
        result = (me - them + 1) % 3
        total += me + 1 + result * 3
    return total

def as_result(rounds):
    total = 0
    for them, result in rounds:
        # one step back from their shape loses, one step on wins
        me = (them + result - 1) % 3
        total += me + 1 + result * 3
    return total

example = parse("A Y\nB X\nC Z")
assert as_shape(example) == 15
assert as_result(example) == 12

with open("input.txt") as f:
    rounds = parse(f.read())

print("Part 1:", as_shape(rounds))
print("Part 2:", as_result(rounds))
