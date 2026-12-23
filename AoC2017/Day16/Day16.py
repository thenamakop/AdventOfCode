# Keep the line as a list and apply each move to it: a spin is a slice swap, and
# the other two just swap two places (looked up by name for a partner move).

def dance(line, moves):
    line = list(line)
    for move in moves:
        if move[0] == "s":
            n = int(move[1:])
            line = line[-n:] + line[:-n]
            continue
        a, b = move[1:].split("/")
        if move[0] == "x":
            i, j = int(a), int(b)
        else:
            i, j = line.index(a), line.index(b)
        line[i], line[j] = line[j], line[i]
    return "".join(line)

assert dance("abcde", ["s1", "x3/4", "pe/b"]) == "baedc"

with open("input.txt") as f:
    moves = f.read().strip().split(",")

print("Part 1:", dance("abcdefghijklmnop", moves))
