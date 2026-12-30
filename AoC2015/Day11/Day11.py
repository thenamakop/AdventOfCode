# Treat the password as a number written in letters: add one, carrying past z.
# Keep adding until the three rules all pass.
# For the pairs, skip two characters after a match so pairs can't overlap.
# Part 2 is just searching again from the part 1 password.

with open("input.txt") as f:
    start = f.read().strip()

def bump(p):
    p = list(p)
    i = len(p) - 1
    # like a car's mileage counter: z rolls over to a and the letter before moves up
    while p[i] == "z":
        p[i] = "a"
        i -= 1
    p[i] = chr(ord(p[i]) + 1)
    return "".join(p)

def valid(p):
    # i, o and l are banned because they look like other things
    if any(c in p for c in "iol"):
        return False
    # three letters in a row, like "abc"
    straight = any(ord(p[i]) + 1 == ord(p[i + 1]) and ord(p[i]) + 2 == ord(p[i + 2])
                   for i in range(len(p) - 2))
    if not straight:
        return False
    pairs = set()
    i = 0
    # count different doubled letters like "aa" and "bb"
    while i < len(p) - 1:
        if p[i] == p[i + 1]:
            pairs.add(p[i])
            i += 2
        else:
            i += 1
    return len(pairs) >= 2

def next_password(p):
    p = bump(p)
    while not valid(p):
        p = bump(p)
    return p

assert not valid("hijklmmn")
assert not valid("abbceffg")
assert not valid("abbcegjk")
assert next_password("abcdefgh") == "abcdffaa"
assert next_password("ghijklmn") == "ghjaabcc"

part1 = next_password(start)
print("Part 1:", part1)
print("Part 2:", next_password(part1))
