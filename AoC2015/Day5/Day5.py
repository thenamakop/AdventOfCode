with open("input.txt") as f:
    words = f.read().split()


def is_nice(s):
    vowels = sum(c in "aeiou" for c in s)
    double = any(a == b for a, b in zip(s, s[1:]))
    bad = any(pair in s for pair in ("ab", "cd", "pq", "xy"))
    return vowels >= 3 and double and not bad


print("Part 1:", sum(is_nice(w) for w in words))
