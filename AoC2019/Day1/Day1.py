# Each module needs fuel worked out from its mass: divide by three, drop the
# remainder, take away two. Part 1 adds that up over every module.
# Part 2 says the fuel weighs something too, so keep applying the same rule to
# each new lot of fuel until it stops being positive.

def fuel(mass):
    # the puzzle's recipe for how much fuel a lump of this weight needs
    return mass // 3 - 2

def all_fuel(mass):
    total = 0
    # the fuel needs fuel too, until the extra amount rounds down to nothing
    while (mass := fuel(mass)) > 0:
        total += mass
    return total

assert [fuel(m) for m in (12, 14, 1969, 100756)] == [2, 2, 654, 33583]
assert [all_fuel(m) for m in (14, 1969, 100756)] == [2, 966, 50346]

with open("input.txt") as f:
    masses = [int(x) for x in f.read().split()]

print("Part 1:", sum(map(fuel, masses)))
print("Part 2:", sum(map(all_fuel, masses)))
