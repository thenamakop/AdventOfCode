# Day 5: If You Give A Seed A Fertilizer
#
# A seed number goes through a chain of seven lookup tables, seed to soil, soil
# to fertilizer and so on, and comes out as a location. We want the lowest one.
#
# Part 1: the tables are far too big to write out, so keep the three numbers per
# line and work out each lookup when we need it.
#
# Part 2: the seed numbers are really start and length pairs, billions of seeds
# in all. So push whole stretches of numbers through each table, cutting a
# stretch wherever a table line starts or ends partway through it.


def parse(text):
    seeds, *blocks = text.strip().split("\n\n")
    seeds = [int(n) for n in seeds.split()[1:]]
    # each table is a list of (destination, source, length), minus its title line
    tables = [[tuple(map(int, line.split())) for line in block.split("\n")[1:]]
              for block in blocks]
    return seeds, tables


def look_up(number, table):
    for dest, source, length in table:
        if source <= number < source + length:
            return dest + number - source
    # not listed, so it stays as it is
    return number


def lowest_location(seeds, tables):
    for table in tables:
        seeds = [look_up(seed, table) for seed in seeds]
    return min(seeds)


def move_ranges(ranges, table):
    moved = []
    for dest, source, length in table:
        left_over = []
        for start, end in ranges:
            # the part of this stretch that the line covers (end not included)
            low, high = max(start, source), min(end, source + length)
            if low < high:
                moved.append((low + dest - source, high + dest - source))
                # the bits sticking out either side may match a later line
                if start < low:
                    left_over.append((start, low))
                if high < end:
                    left_over.append((high, end))
            else:
                left_over.append((start, end))
        ranges = left_over
    # whatever no line covered stays as it is
    return moved + ranges


def lowest_in_ranges(seeds, tables):
    ranges = [(start, start + size) for start, size in zip(seeds[::2], seeds[1::2])]
    for table in tables:
        ranges = move_ranges(ranges, table)
    return min(start for start, end in ranges)


example = """
seeds: 79 14 55 13

seed-to-soil map:
50 98 2
52 50 48

soil-to-fertilizer map:
0 15 37
37 52 2
39 0 15

fertilizer-to-water map:
49 53 8
0 11 42
42 0 7
57 7 4

water-to-light map:
88 18 7
18 25 70

light-to-temperature map:
45 77 23
81 45 19
68 64 13

temperature-to-humidity map:
0 69 1
1 0 69

humidity-to-location map:
60 56 37
56 93 4
"""

assert lowest_location(*parse(example)) == 35
assert lowest_in_ranges(*parse(example)) == 46

with open("input.txt") as f:
    seeds, tables = parse(f.read())

print("Part 1:", lowest_location(seeds, tables))
print("Part 2:", lowest_in_ranges(seeds, tables))
