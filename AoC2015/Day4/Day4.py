# There is no shortcut for reversing MD5, so try 1, 2, 3... until the hash starts
# with enough zeroes. Brute force is what the puzzle is asking for.
# Part 2 can resume from the part 1 answer, since nothing smaller had five zeroes.

from hashlib import md5

with open("input.txt") as f:
    key = f.read().strip()


def mine(zeroes, start=1):
    n = start
    # keep counting up until the scrambled text starts with enough zeroes
    while not md5(f"{key}{n}".encode()).hexdigest().startswith("0" * zeroes):
        n += 1
    return n


# five zeroes first
p1 = mine(5)
# a six-zero hash also starts with five, so part 2 can pick up where part 1 stopped
p2 = mine(6, p1)

print("Part 1:", p1)
print("Part 2:", p2)
