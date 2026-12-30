# Go through the indexes, and for each first triple look ahead 1000 hashes for
# five of the same. The cache means every hash is only computed once even though
# the look aheads overlap. Part 2 hashes each one 2016 more times.

import re
from functools import cache
from hashlib import md5

@cache
def digest(text, stretch):
    h = md5(text.encode()).hexdigest()
    # scramble the result again and again to slow things down
    for _ in range(stretch):
        h = md5(h.encode()).hexdigest()
    return h

def last_key(salt, stretch=0):
    found = 0
    i = -1
    while found < 64:
        i += 1
        # look for a character three times in a row
        triple = re.search(r"(.)\1\1", digest(salt + str(i), stretch))
        if triple:
            # a key needs the same character five times in one of the next 1000
            five = triple[1] * 5
            if any(five in digest(salt + str(j), stretch) for j in range(i + 1, i + 1001)):
                found += 1
    return i

assert last_key("abc") == 22728
assert digest("abc0", 2016).startswith("a107ff")
assert last_key("abc", 2016) == 22551

with open("input.txt") as f:
    salt = f.read().strip()

print("Part 1:", last_key(salt))
print("Part 2:", last_key(salt, 2016))
