# Total up the customs answers per group. Each person is a set of letters and
# groups are split by blank lines. Part 1 counts what anyone in a group said yes
# to, which is the union of their sets. Part 2 counts what everyone said, which
# is the intersection.

def total(text, combine):
    # each person becomes a set of the letters they answered
    groups = [[set(person) for person in block.split()]
              for block in text.split("\n\n")]
    # count the letters left after combining everyone's answers
    return sum(len(combine(*group)) for group in groups)

example = "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb"
assert total(example, set.union) == 11
assert total(example, set.intersection) == 6

with open("input.txt") as f:
    answers = f.read()

print("Part 1:", total(answers, set.union))
print("Part 2:", total(answers, set.intersection))
