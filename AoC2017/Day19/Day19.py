# Walk the diagram one square at a time, keeping the direction. Only a + changes
# it (to whichever side has something drawn), letters are noted on the way, and
# the path ends on the first blank.

def follow(rows):
    def at(r, c):
        if 0 <= r < len(rows) and 0 <= c < len(rows[r]):
            return rows[r][c]
        return " "

    r, c = 0, rows[0].index("|")
    dr, dc = 1, 0
    letters = ""
    while at(r, c) != " ":
        if at(r, c).isalpha():
            letters += at(r, c)
        elif at(r, c) == "+":
            dr, dc = (dc, dr) if at(r + dc, c + dr) != " " else (-dc, -dr)
        r, c = r + dr, c + dc
    return letters

example = [
    "     |          ",
    "     |  +--+    ",
    "     A  |  C    ",
    " F---|----E|--+ ",
    "     |  |  |  D ",
    "     +B-+  +--+ ",
]
assert follow(example) == "ABCDEF"

with open("input.txt") as f:
    rows = f.read().split("\n")

print("Part 1:", follow(rows))
