# Keep the line as a list and apply each move to it: a spin is a slice swap, and
# the other two just swap two places (looked up by name for a partner move).
# A billion dances is too many to run, but the order soon comes back to where it
# began, so only the remainder after whole loops matters.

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

def repeat(start, moves, times):
    seen = [start]
    while True:
        line = dance(seen[-1], moves)
        if line == start:
            return seen[times % len(seen)]
        seen.append(line)

assert repeat("abcde", ["s1", "x3/4", "pe/b"], 2) == "ceadb"

with open("input.txt") as f:
    moves = f.read().strip().split(",")

print("Part 1:", dance("abcdefghijklmnop", moves))
print("Part 2:", repeat("abcdefghijklmnop", moves, 1_000_000_000))
