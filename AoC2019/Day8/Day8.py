# A picture sent as one long string of digits, stacked layers of 25 by 6 pixels.
# Part 1 finds the layer with the fewest zeros and multiplies its count of ones
# by its count of twos.
# Part 2 lays the layers on top of each other: 2 is see-through, so each pixel
# takes the first colour that isn't 2. Print it and read the letters by eye.

def layers(digits, size):
    return [digits[i:i + size] for i in range(0, len(digits), size)]

def checksum(digits, size):
    # the layer with the fewest zeros
    layer = min(layers(digits, size), key=lambda l: l.count("0"))
    return layer.count("1") * layer.count("2")

def decode(digits, width, height):
    stacks = zip(*layers(digits, width * height))
    # for each dot, the top-most colour that isn't see-through wins
    pixels = "".join(next(c for c in stack if c != "2") for stack in stacks)
    return layers(pixels, width)

assert layers("123456789012", 6) == ["123456", "789012"]
assert checksum("001122012212", 6) == 6
assert decode("0222112222120000", 2, 2) == ["01", "10"]

with open("input.txt") as f:
    digits = f.read().strip()

assert len(digits) % 150 == 0

print("Part 1:", checksum(digits, 150))
print("Part 2:")
for row in decode(digits, 25, 6):
    print(row.replace("0", " ").replace("1", "#"))
