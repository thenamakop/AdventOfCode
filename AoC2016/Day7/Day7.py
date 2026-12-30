# Splitting on brackets puts the outside parts at even positions and the bracket
# parts at odd ones. TLS wants an ABBA outside and none inside.
# SSL wants an ABA outside whose mirror BAB is inside some bracket.

import re

abba = re.compile(r"(.)(?!\1)(.)\2\1")
# lookahead so overlapping ones like zazbz are all found
aba = re.compile(r"(?=(.)(?!\1)(.)\1)")

def split(ip):
    parts = re.split(r"[\[\]]", ip)
    # text outside the brackets, then text inside them
    return parts[::2], parts[1::2]

def tls(ip):
    outside, inside = split(ip)
    return any(map(abba.search, outside)) and not any(map(abba.search, inside))

def ssl(ip):
    outside, inside = split(ip)
    hyper = " ".join(inside)
    # is the mirror-image pattern hiding inside any bracket?
    return any(b + a + b in hyper for part in outside for a, b in aba.findall(part))

assert tls("abba[mnop]qrst")
assert not tls("abcd[bddb]xyyx")
assert not tls("aaaa[qwer]tyui")
assert tls("ioxxoj[asdfgh]zxcvbn")
assert ssl("aba[bab]xyz")
assert not ssl("xyx[xyx]xyx")
assert ssl("aaa[kek]eke")
assert ssl("zazbz[bzb]cdb")

with open("input.txt") as f:
    ips = f.read().split()

print("Part 1:", sum(map(tls, ips)))
print("Part 2:", sum(map(ssl, ips)))
