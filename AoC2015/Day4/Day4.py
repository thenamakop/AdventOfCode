from hashlib import md5

with open("input.txt") as f:
    key = f.read().strip()


def mine(zeroes, start=1):
    n = start
    while not md5(f"{key}{n}".encode()).hexdigest().startswith("0" * zeroes):
        n += 1
    return n


p1 = mine(5)
# a six-zero hash also starts with five, so part 2 can pick up where part 1 stopped
p2 = mine(6, p1)

print("Part 1:", p1)
print("Part 2:", p2)
