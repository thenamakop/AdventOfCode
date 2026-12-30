# Each elf lists the calories of their snacks, one per line, with a blank line
# between elves. Add up each elf's lot and Part 1 is the biggest total.
# Part 2 wants the three biggest added together, so sort the totals once and
# take from the top for both.

def totals(text):
    # a blank line marks where one elf ends and the next begins
    elves = text.strip().split("\n\n")
    # smallest load first, so the heaviest ones are at the end
    return sorted(sum(map(int, elf.split())) for elf in elves)

example = """1000
2000
3000

4000

5000
6000

7000
8000
9000

10000"""
assert totals(example)[-1] == 24000
assert sum(totals(example)[-3:]) == 45000

with open("input.txt") as f:
    carried = totals(f.read())

print("Part 1:", carried[-1])
print("Part 2:", sum(carried[-3:]))
