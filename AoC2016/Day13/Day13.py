def is_open(x, y, fav):
    n = x * x + 3 * x + 2 * x * y + y + y * y + fav
    return bin(n).count("1") % 2 == 0

def steps_to(goal, fav):
    seen = {(1, 1)}
    todo = [(1, 1)]
    steps = 0
    while goal not in seen:
        steps += 1
        nxt = []
        for x, y in todo:
            for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if a >= 0 and b >= 0 and (a, b) not in seen and is_open(a, b, fav):
                    seen.add((a, b))
                    nxt.append((a, b))
        todo = nxt
    return steps

assert steps_to((7, 4), 10) == 11

with open("input.txt") as f:
    fav = int(f.read())

print("Part 1:", steps_to((31, 39), fav))
