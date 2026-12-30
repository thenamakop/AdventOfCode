# Each row depends only on the one above, and the four trap rules boil down to
# "the tiles left and right are different". Count safe tiles row by row.
# Part 2 is just many more rows.

def rows(row, count):
    # one row at a time
    for _ in range(count):
        yield row
        # all four trap rules come down to "left and right differ"
        wide = "." + row + "."
        # work out the next row from the current one
        row = "".join("^" if a != b else "." for a, b in zip(wide, wide[2:]))

def safe(first, count):
    return sum(row.count(".") for row in rows(first, count))

assert list(rows("..^^.", 3)) == ["..^^.", ".^^^^", "^^..^"]
assert safe(".^^.^.^^^^", 10) == 38

with open("input.txt") as f:
    first = f.read().strip()

print("Part 1:", safe(first, 40))
print("Part 2:", safe(first, 400000))
