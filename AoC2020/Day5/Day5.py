# Decode boarding passes. The row and column halving is just a binary number:
# B and R are ones, F and L are zeros, and the whole ten letters give the seat
# ID directly. Part 1 wants the highest ID. Part 2 wants the one gap in the run
# of IDs, which is my own seat.

BITS = str.maketrans("FBLR", "0101")

def seat_id(code):
    # swap the letters for 0s and 1s and read it as a binary number
    return int(code.translate(BITS), 2)

def missing(ids):
    # the seat number that is skipped in the list
    return min(set(range(min(ids), max(ids))) - set(ids))

assert seat_id("FBFBBFFRLR") == 357
assert seat_id("BFFFBBFRRR") == 567
assert seat_id("FFFBBBFRRR") == 119
assert seat_id("BBFFBBFRLL") == 820
assert missing([5, 6, 8, 9]) == 7

with open("input.txt") as f:
    ids = [seat_id(code) for code in f.read().split()]

print("Part 1:", max(ids))
print("Part 2:", missing(ids))
