# Build the best bridge from two-ended parts, starting at port 0. Search depth
# first: from the open port try every part that still fits, carrying (length,
# strength) back up.
# Part 1 takes the biggest strength; part 2 compares the pairs as they are, so
# length wins first.

def parse(text):
    return [tuple(map(int, line.split("/"))) for line in text.split()]

def best(parts, key, port=0):
    top = (0, 0)
    for i, (a, b) in enumerate(parts):
        # this piece fits, so use it and see how far we can get with the rest
        if port in (a, b):
            length, strength = best(parts[:i] + parts[i + 1:], key, a + b - port)
            # keep whichever bridge is better
            top = max(top, (length + 1, strength + a + b), key=key)
    return top

strength = lambda bridge: bridge[1]
longest = lambda bridge: bridge

example = parse("0/2 2/2 2/3 3/4 3/5 0/1 10/1 9/10")
assert best(example, strength)[1] == 31
assert best(example, longest)[1] == 19

with open("input.txt") as f:
    parts = parse(f.read())

print("Part 1:", best(parts, strength)[1])
print("Part 2:", best(parts, longest)[1])
