# A donut shaped maze where matching two letter labels are portals, one step from
# one to the other. Find the shortest way from AA to ZZ with a breadth first
# search. In Part 2 an inner portal goes one level deeper and an outer one comes
# back up, so the level becomes part of the position. AA and ZZ only exist on
# the top level, and there is nothing above it.

STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def parse(text):
    rows = text.rstrip("\n").split("\n")
    width = max(map(len, rows))
    rows = [row.ljust(width) for row in rows]

    def mark(x, y):
        inside = 0 <= y < len(rows) and 0 <= x < width
        return rows[y][x] if inside else " "

    floor = set()
    labels = {}
    for y in range(len(rows)):
        for x in range(width):
            if mark(x, y) != ".":
                continue
            # an open square; check whether a two letter label sits next to it
            floor.add((x, y))
            for dx, dy in STEPS:
                near = mark(x + dx, y + dy), mark(x + 2 * dx, y + 2 * dy)
                if all(letter.isupper() for letter in near):
                    # read the two letters left to right, or top to bottom
                    name = "".join(near if dx + dy > 0 else near[::-1])
                    labels.setdefault(name, []).append((x, y))

    jumps = {}
    for name, ends in labels.items():
        if name in ("AA", "ZZ"):
            continue
        a, b = ends
        for here, there in ((a, b), (b, a)):
            x, y = here
            # portals on the outside edge take us up, inside ones take us down
            outer = x in (2, width - 3) or y in (2, len(rows) - 3)
            jumps[here] = there, -1 if outer else 1
    return floor, jumps, labels["AA"][0], labels["ZZ"][0]

def shortest(maze, levels=False):
    floor, jumps, start, end = maze
    queue = [(start, 0, 0)]
    seen = {(start, 0)}
    for place, level, steps in queue:
        if place == end and level == 0:
            return steps
        x, y = place
        ahead = [((x + dx, y + dy), level) for dx, dy in STEPS]
        if place in jumps:
            there, change = jumps[place]
            # a portal takes us to its twin, maybe a level up or down
            ahead.append((there, level + change if levels else 0))
        for spot, floor_number in ahead:
            if spot in floor and floor_number >= 0 and (spot, floor_number) not in seen:
                seen.add((spot, floor_number))
                queue.append((spot, floor_number, steps + 1))

small = """\
         A           
         A           
  #######.#########  
  #######.........#  
  #######.#######.#  
  #######.#######.#  
  #######.#######.#  
  #####  B    ###.#  
BC...##  C    ###.#  
  ##.##       ###.#  
  ##...DE  F  ###.#  
  #####    G  ###.#  
  #########.#####.#  
DE..#######...###.#  
  #.#########.###.#  
FG..#########.....#  
  ###########.#####  
             Z       
             Z       
"""
larger = """\
                   A               
                   A               
  #################.#############  
  #.#...#...................#.#.#  
  #.#.#.###.###.###.#########.#.#  
  #.#.#.......#...#.....#.#.#...#  
  #.#########.###.#####.#.#.###.#  
  #.............#.#.....#.......#  
  ###.###########.###.#####.#.#.#  
  #.....#        A   C    #.#.#.#  
  #######        S   P    #####.#  
  #.#...#                 #......VT
  #.#.#.#                 #.#####  
  #...#.#               YN....#.#  
  #.###.#                 #####.#  
DI....#.#                 #.....#  
  #####.#                 #.###.#  
ZZ......#               QG....#..AS
  ###.###                 #######  
JO..#.#.#                 #.....#  
  #.#.#.#                 ###.#.#  
  #...#..DI             BU....#..LF
  #####.#                 #.#####  
YN......#               VT..#....QG
  #.###.#                 #.###.#  
  #.#...#                 #.....#  
  ###.###    J L     J    #.#.###  
  #.....#    O F     P    #.#...#  
  #.###.#####.#.#####.#####.###.#  
  #...#.#.#...#.....#.....#.#...#  
  #.#####.###.###.#.#.#########.#  
  #...#.#.....#...#.#.#.#.....#.#  
  #.###.#####.###.###.#.#.#######  
  #.#.........#...#.............#  
  #########.###.###.#############  
           B   J   C               
           U   P   P               
"""
deep = """\
             Z L X W       C                 
             Z P Q B       K                 
  ###########.#.#.#.#######.###############  
  #...#.......#.#.......#.#.......#.#.#...#  
  ###.#.#.#.#.#.#.#.###.#.#.#######.#.#.###  
  #.#...#.#.#...#.#.#...#...#...#.#.......#  
  #.###.#######.###.###.#.###.###.#.#######  
  #...#.......#.#...#...#.............#...#  
  #.#########.#######.#.#######.#######.###  
  #...#.#    F       R I       Z    #.#.#.#  
  #.###.#    D       E C       H    #.#.#.#  
  #.#...#                           #...#.#  
  #.###.#                           #.###.#  
  #.#....OA                       WB..#.#..ZH
  #.###.#                           #.#.#.#  
CJ......#                           #.....#  
  #######                           #######  
  #.#....CK                         #......IC
  #.###.#                           #.###.#  
  #.....#                           #...#.#  
  ###.###                           #.#.#.#  
XF....#.#                         RF..#.#.#  
  #####.#                           #######  
  #......CJ                       NM..#...#  
  ###.#.#                           #.###.#  
RE....#.#                           #......RF
  ###.###        X   X       L      #.#.#.#  
  #.....#        F   Q       P      #.#.#.#  
  ###.###########.###.#######.#########.###  
  #.....#...#.....#.......#...#.....#.#...#  
  #####.#.###.#######.#######.###.###.#.#.#  
  #.......#.......#.#.#.#.#...#...#...#.#.#  
  #####.###.#####.#.#.#.#.###.###.#.###.###  
  #.......#.....#.#...#...............#...#  
  #############.#.#.###.###################  
               A O F   N                     
               A A D   M                     
"""
assert shortest(parse(small)) == 23
assert shortest(parse(larger)) == 58
assert shortest(parse(small), levels=True) == 26
assert shortest(parse(deep), levels=True) == 396

with open("input.txt") as f:
    maze = parse(f.read())

print("Part 1:", shortest(maze))
print("Part 2:", shortest(maze, levels=True))
