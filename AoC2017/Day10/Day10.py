# Instead of wrapping slices round the end, rotate the whole list so the current
# position sits at the front, reverse the front, and rotate it back.

def knot(lengths, size=256):
    ring = list(range(size))
    pos = skip = 0
    for length in lengths:
        turned = ring[pos:] + ring[:pos]
        turned[:length] = turned[:length][::-1]
        ring = turned[size - pos:] + turned[:size - pos]
        pos = (pos + length + skip) % size
        skip += 1
    return ring

assert knot([3, 4, 1, 5], 5) == [3, 4, 2, 1, 0]

with open("input.txt") as f:
    text = f.read().strip()

ring = knot(map(int, text.split(",")))
print("Part 1:", ring[0] * ring[1])
