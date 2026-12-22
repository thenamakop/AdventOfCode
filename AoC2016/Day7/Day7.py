import re

abba = re.compile(r"(.)(?!\1)(.)\2\1")

def tls(ip):
    parts = re.split(r"[\[\]]", ip)
    outside, inside = parts[::2], parts[1::2]
    return any(map(abba.search, outside)) and not any(map(abba.search, inside))

assert tls("abba[mnop]qrst")
assert not tls("abcd[bddb]xyyx")
assert not tls("aaaa[qwer]tyui")
assert tls("ioxxoj[asdfgh]zxcvbn")

with open("input.txt") as f:
    ips = f.read().split()

print("Part 1:", sum(map(tls, ips)))
