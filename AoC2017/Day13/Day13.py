# A scanner with range r is back at the top every 2 * (r - 1) picoseconds, so
# there is no need to move anything. The packet reaches layer d at time d and is
# caught if d is a multiple of that period.
# For part 2 the arrival time is delay + d, so try delays until no layer lines up.

def parse(text):
    layers = []
    for line in text.strip().split("\n"):
        depth, size = line.split(": ")
        layers.append((int(depth), int(size)))
    return layers

def severity(layers):
    return sum(d * r for d, r in layers if d % (2 * (r - 1)) == 0)

example = parse("0: 3\n1: 2\n4: 4\n6: 4")
assert severity(example) == 24

def safe_delay(layers):
    delay = 0
    while any((delay + d) % (2 * (r - 1)) == 0 for d, r in layers):
        delay += 1
    return delay

assert safe_delay(example) == 10

with open("input.txt") as f:
    layers = parse(f.read())

print("Part 1:", severity(layers))
print("Part 2:", safe_delay(layers))
