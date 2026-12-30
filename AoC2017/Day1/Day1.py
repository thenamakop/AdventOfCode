# The captcha adds up every digit that matches the next one, wrapping round at
# the end. Line the string up against a copy of itself shifted by one and
# compare them pairwise.
# Part 2 compares with the digit halfway round, which is just a bigger shift.

def captcha(digits, ahead=1):
    # a copy of the digits slid along, so partners sit side by side
    shifted = digits[ahead:] + digits[:ahead]
    # add up each digit that matches its partner
    return sum(int(a) for a, b in zip(digits, shifted) if a == b)

assert captcha("1122") == 3
assert captcha("1111") == 4
assert captcha("1234") == 0
assert captcha("91212129") == 9
for digits, total in [("1212", 6), ("1221", 0), ("123425", 4), ("123123", 12), ("12131415", 4)]:
    assert captcha(digits, len(digits) // 2) == total

with open("input.txt") as f:
    digits = f.read().strip()

print("Part 1:", captcha(digits))
print("Part 2:", captcha(digits, len(digits) // 2))
