# Three sides make a triangle when the two shortest add up to more than the
# longest, so sort first and do one comparison.
# Part 2 reads the same numbers down the columns, in groups of three.

def possible(sides):
    # shortest sides first
    a, b, c = sorted(sides)
    return a + b > c

def by_columns(rows):
    # read down each column and cut it into groups of three
    return [col[i:i+3] for col in zip(*rows) for i in range(0, len(col), 3)]

assert not possible((5, 10, 25))
example = [[101, 301, 501], [102, 302, 502], [103, 303, 503]]
assert by_columns(example) == [(101, 102, 103), (301, 302, 303), (501, 502, 503)]

with open("input.txt") as f:
    rows = [list(map(int, line.split())) for line in f]

print("Part 1:", sum(map(possible, rows)))
print("Part 2:", sum(map(possible, by_columns(rows))))
