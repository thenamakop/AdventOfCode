# Each row of the disk is the knot hash (from day 10) of "key-row", read as 128
# bits. Part 1 just counts the used squares, kept here as a set of coordinates.

from functools import reduce
from operator import xor

def knot_hash(text):
    lengths = list(text.encode()) + [17, 31, 73, 47, 23]
    ring = list(range(256))
    pos = skip = 0
    for length in lengths * 64:
        turned = ring[pos:] + ring[:pos]
        turned[:length] = turned[:length][::-1]
        ring = turned[256 - pos:] + turned[:256 - pos]
        pos = (pos + length + skip) % 256
        skip += 1
    return "".join(f"{reduce(xor, ring[i:i + 16]):02x}" for i in range(0, 256, 16))

def used_squares(key):
    used = set()
    for row in range(128):
        bits = f"{int(knot_hash(f'{key}-{row}'), 16):0128b}"
        used.update((row, col) for col, bit in enumerate(bits) if bit == "1")
    return used

assert knot_hash("AoC 2017") == "33efeb34ea91902bb2f59c9920caa6cd"
example = used_squares("flqrgnkx")
assert len(example) == 8108

with open("input.txt") as f:
    used = used_squares(f.read().strip())

print("Part 1:", len(used))
