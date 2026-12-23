# Nothing clever here, just run both generators and compare the low 16 bits of
# each pair. The loop is kept flat because it runs 40 million times.

def judge(a, b, pairs):
    count = 0
    for _ in range(pairs):
        a = a * 16807 % 2147483647
        b = b * 48271 % 2147483647
        if a & 0xffff == b & 0xffff:
            count += 1
    return count

assert judge(65, 8921, 5) == 1
assert judge(65, 8921, 40_000_000) == 588

with open("input.txt") as f:
    a, b = [int(line.split()[-1]) for line in f]

print("Part 1:", judge(a, b, 40_000_000))
