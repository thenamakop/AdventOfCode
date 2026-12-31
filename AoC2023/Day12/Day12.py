# Day 12: Hot Springs
#
# Each row shows springs as working (.), damaged (#) or unknown (?), followed by
# the sizes of the damaged groups in order. How many ways can the ?s be filled?
#
# Part 1: work along the row from the left. At each spot either leave a working
# spring there, or put the whole next damaged group there. Remember the answers,
# since the same tail of a row comes up again and again.
#
# Part 2: every row is really five copies of itself joined by ?. The remembering
# from part 1 is what keeps this quick.

from functools import cache


def parse(text):
    rows = []
    for line in text.strip().split("\n"):
        springs, sizes = line.split()
        # a tuple, so that count() can remember it
        rows.append((springs, tuple(int(n) for n in sizes.split(","))))
    return rows


@cache
def count(springs, groups):
    if not groups:
        # one way to finish, unless a damaged spring is still unaccounted for
        return 0 if "#" in springs else 1
    if not springs:
        return 0

    ways = 0
    # a working spring here
    if springs[0] in ".?":
        ways += count(springs[1:], groups)

    # or the next group starts here: it must fit, and must not run into a #
    size = groups[0]
    if (len(springs) >= size and "." not in springs[:size]
            and springs[size:size + 1] != "#"):
        # also skip the working spring that has to follow it
        ways += count(springs[size + 1:], groups[1:])
    return ways


def total(rows):
    return sum(count(springs, groups) for springs, groups in rows)


def unfold(rows):
    # springs get a ? between the copies, the sizes are simply repeated
    return [("?".join([springs] * 5), groups * 5) for springs, groups in rows]


example = """
???.### 1,1,3
.??..??...?##. 1,1,3
?#?#?#?#?#?#?#? 1,3,1,6
????.#...#... 4,1,1
????.######..#####. 1,6,5
?###???????? 3,2,1
"""

assert total(parse(example)) == 21
assert total(unfold(parse(example))) == 525152

with open("input.txt") as f:
    rows = parse(f.read())

print("Part 1:", total(rows))
print("Part 2:", total(unfold(rows)))
