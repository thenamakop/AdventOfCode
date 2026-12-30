# A card and a door each publish 7 raised to a secret count, mod a small prime.
# Small enough to just keep multiplying by 7 until one public key appears, then
# raise the other key to that count. There is no second puzzle on the last day.

MOD = 20201227

def loop_size(key):
    value, loops = 1, 0
    # keep multiplying until we hit the public key, counting as we go
    while value != key:
        value = value * 7 % MOD
        loops += 1
    return loops

def secret(card, door):
    # use the other side's public key to get the shared secret
    return pow(door, loop_size(card), MOD)

assert loop_size(5764801) == 8
assert loop_size(17807724) == 11
assert secret(5764801, 17807724) == 14897079

with open("input.txt") as f:
    card, door = map(int, f.read().split())

print("Part 1:", secret(card, door))
