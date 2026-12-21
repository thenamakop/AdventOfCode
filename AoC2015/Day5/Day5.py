with open("input.txt") as f:
    words = f.read().split()


def is_nice(s):
    vowels = sum(c in "aeiou" for c in s)
    double = any(a == b for a, b in zip(s, s[1:]))
    bad = any(pair in s for pair in ("ab", "cd", "pq", "xy"))
    return vowels >= 3 and double and not bad


def is_nice2(s):
    # looking for the pair only after the two letters it uses rules out overlaps
    pair = any(s[i:i+2] in s[i+2:] for i in range(len(s) - 1))
    sandwich = any(a == b for a, b in zip(s, s[2:]))
    return pair and sandwich


print("Part 1:", sum(is_nice(w) for w in words))
print("Part 2:", sum(is_nice2(w) for w in words))
