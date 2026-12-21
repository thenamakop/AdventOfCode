from hashlib import md5

with open("input.txt") as f:
    key = f.read().strip()

n = 1
while not md5(f"{key}{n}".encode()).hexdigest().startswith("00000"):
    n += 1

print("Part 1:", n)
