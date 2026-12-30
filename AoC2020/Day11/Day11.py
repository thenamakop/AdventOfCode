# Seats fill and empty like a game of life until nothing changes. Work out each
# seat's neighbours once, then repeat the rounds. Part 1 looks at the eight
# tiles around a seat and leaves at four taken. Part 2 looks along the eight
# directions to the first seat in sight and leaves at five.

DIRECTIONS = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]

def neighbours(rows, sight):
    seats = {(x, y) for y, row in enumerate(rows) for x, mark in enumerate(row) if mark == "L"}
    height, width = len(rows), len(rows[0])
    near = {}
    for x, y in seats:
        near[x, y] = []
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            while sight and 0 <= nx < width and 0 <= ny < height and (nx, ny) not in seats:
                # part 2 looks past empty floor to the next seat
                nx, ny = nx + dx, ny + dy
            if (nx, ny) in seats:
                near[x, y].append((nx, ny))
    return near

def settle(rows, sight, limit):
    near = neighbours(rows, sight)
    taken = set()
    while True:
        after = set()
        for seat, around in near.items():
            count = sum(other in taken for other in around)
            # sitters stay if not too crowded, empty seats fill if nobody is near
            if (count < limit) if seat in taken else (count == 0):
                after.add(seat)
        # a round with no changes means things have settled
        if after == taken:
            return len(taken)
        taken = after

example = """
L.LL.LL.LL
LLLLLLL.LL
L.L.L..L..
LLLL.LL.LL
L.LL.LL.LL
L.LLLLL.LL
..L.L.....
LLLLLLLLLL
L.LLLLLL.L
L.LLLLL.LL
""".split()
assert settle(example, False, 4) == 37
assert settle(example, True, 5) == 26

with open("input.txt") as f:
    rows = f.read().split()

print("Part 1:", settle(rows, False, 4))
print("Part 2:", settle(rows, True, 5))
