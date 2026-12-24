# Depth first over every bridge: from the open port, try each part that still
# fits, and carry the strength back up. There are few enough parts to try all.

def parse(text):
    return [tuple(map(int, line.split("/"))) for line in text.split()]

def strongest(parts, port=0):
    best = 0
    for i, (a, b) in enumerate(parts):
        if port in (a, b):
            rest = parts[:i] + parts[i + 1:]
            best = max(best, a + b + strongest(rest, a + b - port))
    return best

example = parse("0/2 2/2 2/3 3/4 3/5 0/1 10/1 9/10")
assert strongest(example) == 31

with open("input.txt") as f:
    parts = parse(f.read())

print("Part 1:", strongest(parts))
