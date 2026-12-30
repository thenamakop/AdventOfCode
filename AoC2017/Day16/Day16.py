# A line of programs dances: spins, swaps by position and swaps by name,
# applied one move at a time to a list.
# Part 2 asks for a billion dances. The order soon returns to the start, so
# only the remainder after whole loops matters.

def dance(line, moves):
    line = list(line)
    for move in moves:
        # spin: move some from the back to the front
        if move[0] == "s":
            n = int(move[1:])
            line = line[-n:] + line[:-n]
            continue
        # the other two moves swap a pair, by position or by name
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
            # the dance has come round to the start, so skip all the full loops
            return seen[times % len(seen)]
        seen.append(line)

assert repeat("abcde", ["s1", "x3/4", "pe/b"], 2) == "ceadb"

with open("input.txt") as f:
    moves = f.read().strip().split(",")

print("Part 1:", dance("abcdefghijklmnop", moves))
print("Part 2:", repeat("abcdefghijklmnop", moves, 1_000_000_000))
