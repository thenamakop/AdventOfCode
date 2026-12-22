import re
from functools import cache
from hashlib import md5

@cache
def digest(text):
    return md5(text.encode()).hexdigest()

def last_key(salt):
    found = 0
    i = -1
    while found < 64:
        i += 1
        triple = re.search(r"(.)\1\1", digest(salt + str(i)))
        if triple:
            five = triple[1] * 5
            if any(five in digest(salt + str(j)) for j in range(i + 1, i + 1001)):
                found += 1
    return i

assert last_key("abc") == 22728

with open("input.txt") as f:
    salt = f.read().strip()

print("Part 1:", last_key(salt))
