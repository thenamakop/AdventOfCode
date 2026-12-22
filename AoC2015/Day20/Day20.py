with open("input.txt") as f:
    target = int(f.read())

def presents(limit):
    houses = [0] * limit
    for elf in range(1, limit):
        for h in range(elf, limit, elf):
            houses[h] += elf * 10
    return houses

assert presents(10)[1:] == [10, 30, 40, 70, 60, 120, 80, 150, 130]

# house n always gets at least 10n from elf n, so this is far enough
houses = presents(target // 10 + 1)
print("Part 1:", next(h for h, n in enumerate(houses) if n >= target))
