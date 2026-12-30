# Tie knots in a circle of numbers by reversing stretches of it. Rather than
# slicing across the end, rotate the list so the current position is at the
# front, reverse, and rotate back.
# Part 2 runs 64 rounds, keeping position and skip size between them, then XORs
# each block of 16 into one byte.

from functools import reduce
from operator import xor

def knot(lengths, size=256):
    lengths = list(lengths)
    ring = list(range(size))
    pos = skip = 0
    # one knot for each length in the list
    for length in lengths:
        # spin the circle so our spot is at the front, flip a chunk, spin it back
        turned = ring[pos:] + ring[:pos]
        turned[:length] = turned[:length][::-1]
        ring = turned[size - pos:] + turned[:size - pos]
        pos = (pos + length + skip) % size
        skip += 1
    return ring

def knot_hash(text):
    # use the letter codes of the text, plus five fixed numbers
    lengths = list(text.encode()) + [17, 31, 73, 47, 23]
    ring = knot(lengths * 64)
    # squash each block of 16 numbers into one, written as two hex letters
    return "".join(f"{reduce(xor, ring[i:i + 16]):02x}" for i in range(0, 256, 16))

assert knot([3, 4, 1, 5], 5) == [3, 4, 2, 1, 0]

assert knot_hash("") == "a2582a3a0e66e6e86e3812dcb672a272"
assert knot_hash("AoC 2017") == "33efeb34ea91902bb2f59c9920caa6cd"
assert knot_hash("1,2,3") == "3efbe78a8d82f29979031a4aa0b16a9d"
assert knot_hash("1,2,4") == "63960835bcdc130f0b66d7ff4f6a5a8e"

with open("input.txt") as f:
    text = f.read().strip()

ring = knot(map(int, text.split(",")))
print("Part 1:", ring[0] * ring[1])
print("Part 2:", knot_hash(text))
