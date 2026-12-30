# Each phase turns a list of digits into a new one: digit n is the last digit of
# a sum weighted by 0, 1, 0, -1, each repeated n times. The weights come in long
# runs, so running totals give each run in one subtraction.
# Part 2 repeats the signal 10000 times and reads from a huge offset. That is in
# the second half, where the weights are just zeros then ones, so each new digit
# is the sum of everything from there to the end. Work backwards from the end.

from itertools import accumulate

def phase(digits):
    totals = [0, *accumulate(digits)]
    size = len(digits)
    out = []
    for n in range(1, size + 1):
        total = 0
        # add the stretches weighted +1, then below subtract the ones weighted -1
        for start in range(n - 1, size, 4 * n):
            total += totals[min(start + n, size)] - totals[start]
        for start in range(3 * n - 1, size, 4 * n):
            total -= totals[min(start + n, size)] - totals[start]
        out.append(abs(total) % 10)
    return out

def first_eight(signal):
    digits = [int(c) for c in signal]
    # run the 100 rounds, then read the first eight digits
    for _ in range(100):
        digits = phase(digits)
    return "".join(map(str, digits[:8]))

def message(signal):
    offset = int(signal[:7])
    length = len(signal) * 10000
    # the shortcut below only works for the back half of the signal
    assert offset >= length // 2
    tail = [int(signal[i % len(signal)]) for i in range(length - 1, offset - 1, -1)]
    for _ in range(100):
        # each digit is just the running total from the end
        tail = [total % 10 for total in accumulate(tail)]
    return "".join(map(str, tail[::-1][:8]))

assert phase([1, 2, 3, 4, 5, 6, 7, 8]) == [4, 8, 2, 2, 6, 1, 5, 8]
assert first_eight("80871224585914546619083218645595") == "24176176"
assert first_eight("19617804207202209144916044189917") == "73745418"
assert first_eight("69317163492948606335995924319873") == "52432133"
assert message("03036732577212944063491565474664") == "84462026"
assert message("02935109699940807407585447034323") == "78725270"
assert message("03081770884921959731165446850517") == "53553731"

with open("input.txt") as f:
    signal = f.read().strip()

print("Part 1:", first_eight(signal))
print("Part 2:", message(signal))
