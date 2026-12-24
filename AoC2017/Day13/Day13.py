# Scanners sweep up and down while a packet crosses the layers. A scanner of
# range r is back on top every 2 * (r - 1) picoseconds, so nothing has to move:
# the packet is caught when its arrival time is a multiple of that.
# Part 2 looks for the first start delay at which no layer lines up.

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
