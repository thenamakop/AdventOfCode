# Grow the data with the flip and reverse rule until it fills the disk, cut it
# to size, then halve it into a checksum until the length is odd.
# Part 2 is a much longer disk, still quick enough to do directly.

def fill(data, size):
    flip = str.maketrans("01", "10")
    # keep growing until the disk is full
    while len(data) < size:
        # add a 0, then a copy that is reversed and has 0s and 1s swapped
        data += "0" + data[::-1].translate(flip)
    return data[:size]

def checksum(data):
    while len(data) % 2 == 0:
        # each pair of digits becomes one: 1 if they match, 0 if not
        data = "".join("1" if a == b else "0" for a, b in zip(data[::2], data[1::2]))
    return data

assert fill("111100001010", 25) == "1111000010100101011110000"
assert checksum("110010110100") == "100"
assert checksum(fill("10000", 20)) == "01100"

with open("input.txt") as f:
    start = f.read().strip()

print("Part 1:", checksum(fill(start, 272)))
# the bigger disk takes a few seconds
print("Part 2:", checksum(fill(start, 35651584)))
