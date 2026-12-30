# Apply each operation to a list of letters.
# Part 2 wants the input that gives a certain output. There are only 40320
# orderings of eight letters, so try them all rather than inverting each step.

from itertools import permutations

def turn(letters, right):
    # slide the letters round the end
    cut = -right % len(letters)
    return letters[cut:] + letters[:cut]

def scramble(word, lines):
    s = list(word)
    for line in lines:
        w = line.split()
        # work out which kind of instruction this is
        if w[0] == "swap":
            if w[1] == "position":
                x, y = int(w[2]), int(w[5])
            else:
                x, y = s.index(w[2]), s.index(w[5])
            s[x], s[y] = s[y], s[x]
        # flip a section back to front
        elif w[0] == "reverse":
            x, y = int(w[2]), int(w[4])
            s[x:y + 1] = s[x:y + 1][::-1]
        elif w[0] == "move":
            s.insert(int(w[5]), s.pop(int(w[2])))
        elif w[1] == "based":
            i = s.index(w[6])
            s = turn(s, 1 + i + (i >= 4))
        else:
            n = int(w[2])
            s = turn(s, n if w[1] == "right" else -n)
    return "".join(s)

# only 8! passwords, so try each one instead of undoing the steps
def unscramble(target, lines):
    # scramble every possible word until one gives the answer
    for guess in permutations(sorted(target)):
        word = "".join(guess)
        if scramble(word, lines) == target:
            return word

example = [
    "swap position 4 with position 0",
    "swap letter d with letter b",
    "reverse positions 0 through 4",
    "rotate left 1 step",
    "move position 1 to position 4",
    "move position 3 to position 0",
    "rotate based on position of letter b",
    "rotate based on position of letter d",
]
assert scramble("abcde", example) == "decab"
assert scramble(unscramble("decab", example), example) == "decab"

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", scramble("abcdefgh", lines))
print("Part 2:", unscramble("fbgdceah", lines))
