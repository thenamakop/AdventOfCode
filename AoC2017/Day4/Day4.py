# A passphrase is fine when turning its words into a set doesn't lose any.
# Part 2: sort the letters of each word first, so anagrams look identical.

def valid(line, anagrams=False):
    words = line.split()
    if anagrams:
        words = ["".join(sorted(w)) for w in words]
    return len(words) == len(set(words))

assert valid("aa bb cc dd ee")
assert not valid("aa bb cc dd aa")
assert valid("aa bb cc dd aaa")
assert valid("abcde fghij", True)
assert not valid("abcde xyz ecdab", True)
assert valid("a ab abc abd abf abj", True)
assert valid("iiii oiii ooii oooi oooo", True)
assert not valid("oiii ioii iioi iiio", True)

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", sum(map(valid, lines)))
print("Part 2:", sum(valid(line, True) for line in lines))
