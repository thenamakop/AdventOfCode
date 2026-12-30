# Points in four dimensions join the same constellation when they are within 3 of
# each other, directly or through a chain. Flood out from any point not yet
# taken, and count how many floods it takes to use them all up.

def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.strip().split("\n")]

def constellations(points):
    left = set(points)
    count = 0
    while left:
        # a point nobody has claimed starts a new group
        count += 1
        todo = [left.pop()]
        while todo:
            a = todo.pop()
            # pull in every point close enough to join this group
            near = [b for b in left if sum(abs(i - j) for i, j in zip(a, b)) <= 3]
            left.difference_update(near)
            todo += near
    return count

assert constellations(parse("""0,0,0,0
3,0,0,0
0,3,0,0
0,0,3,0
0,0,0,3
0,0,0,6
9,0,0,0
12,0,0,0""")) == 2

assert constellations(parse("""-1,2,2,0
0,0,2,-2
0,0,0,-2
-1,2,0,0
-2,-2,-2,2
3,0,2,-1
-1,3,2,2
-1,0,-1,0
0,2,1,-2
3,0,0,0""")) == 4

assert constellations(parse("""1,-1,0,1
2,0,-1,0
3,2,-1,0
0,0,3,1
0,0,-1,-1
2,3,-2,0
-2,2,0,0
2,-2,0,-1
1,-1,0,-1
3,2,0,2""")) == 3

assert constellations(parse("""1,-1,-1,-2
-2,-2,0,1
0,2,1,3
-2,3,-2,1
0,2,3,-2
-1,-1,1,-2
0,-2,-1,0
-2,2,3,-1
1,2,2,0
-1,-2,0,-2""")) == 8

with open("input.txt") as f:
    points = parse(f.read())

print("Part 1:", constellations(points))
