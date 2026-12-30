# Follow a path drawn in ASCII, one square at a time. Keep the direction and
# only change it at a +, noting letters on the way, until the line runs out.
# Part 2 is the number of squares walked.

def follow(rows):
    def at(r, c):
        if 0 <= r < len(rows) and 0 <= c < len(rows[r]):
            return rows[r][c]
        return " "

    r, c = 0, rows[0].index("|")
    dr, dc = 1, 0
    letters = ""
    steps = 0
    # keep walking until the path runs out
    while at(r, c) != " ":
        # pick up any letter on the way
        if at(r, c).isalpha():
            letters += at(r, c)
        elif at(r, c) == "+":
            dr, dc = (dc, dr) if at(r + dc, c + dr) != " " else (-dc, -dr)
        r, c = r + dr, c + dc
        steps += 1
    return letters, steps

example = [
    "     |          ",
    "     |  +--+    ",
    "     A  |  C    ",
    " F---|----E|--+ ",
    "     |  |  |  D ",
    "     +B-+  +--+ ",
]
assert follow(example) == ("ABCDEF", 38)

with open("input.txt") as f:
    rows = f.read().split("\n")

letters, steps = follow(rows)
print("Part 1:", letters)
print("Part 2:", steps)
