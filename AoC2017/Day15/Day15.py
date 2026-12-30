# Two generators multiply away and we count how often their low 16 bits agree.
# Nothing clever, just run them; the loop is kept flat because it runs 40
# million times.
# In part 2 each generator only hands over multiples of its own number, and the
# pairs are matched in the order they arrive.

def judge(a, b, pairs):
    count = 0
    for _ in range(pairs):
        # make the next number on each side
        a = a * 16807 % 2147483647
        b = b * 48271 % 2147483647
        # do the last 16 bits match?
        if a & 0xffff == b & 0xffff:
            count += 1
    return count

assert judge(65, 8921, 5) == 1
assert judge(65, 8921, 40_000_000) == 588

def picky(value, factor, multiple):
    while True:
        value = value * factor % 2147483647
        # only pass on values that divide neatly
        if value % multiple == 0:
            yield value

def judge_picky(a, b, pairs):
    both = zip(range(pairs), picky(a, 16807, 4), picky(b, 48271, 8))
    return sum(x & 0xffff == y & 0xffff for _, x, y in both)

assert judge_picky(65, 8921, 5_000_000) == 309

with open("input.txt") as f:
    a, b = [int(line.split()[-1]) for line in f]

print("Part 1:", judge(a, b, 40_000_000))
print("Part 2:", judge_picky(a, b, 5_000_000))
