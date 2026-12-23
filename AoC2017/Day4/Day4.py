# A passphrase is fine when turning its words into a set doesn't lose any.

def valid(line):
    words = line.split()
    return len(words) == len(set(words))

assert valid("aa bb cc dd ee")
assert not valid("aa bb cc dd aa")
assert valid("aa bb cc dd aaa")

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", sum(map(valid, lines)))
