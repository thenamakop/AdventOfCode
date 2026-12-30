# The submarine gives a report of binary numbers, all the same length.
# Part 1 builds one number from the most common bit in each column and another
# from the least common, then multiplies them. The second is just the first with
# every bit flipped.
# Part 2 whittles the list down one column at a time, keeping the numbers with
# the more common bit there (ties go to 1) until one is left. Doing the same
# with the less common bit gives the other rating, and they get multiplied.

def power(report):
    width = len(report[0])
    gamma = ""
    # look down each column and keep whichever digit shows up more
    for column in zip(*report):
        gamma += "1" if column.count("1") * 2 > len(report) else "0"
    gamma = int(gamma, 2)
    # the other number is the same one with every 0 and 1 swapped
    return gamma * (gamma ^ (2 ** width - 1))

def rating(report, keep_common):
    i = 0
    # throw numbers away, one column at a time, until a single one is left
    while len(report) > 1:
        ones = sum(line[i] == "1" for line in report)
        common = "1" if ones * 2 >= len(report) else "0"
        report = [line for line in report if (line[i] == common) == keep_common]
        i += 1
    return int(report[0], 2)

def life_support(report):
    return rating(report, True) * rating(report, False)

example = """00100 11110 10110 10111 10101 01111
00111 11100 10000 11001 00010 01010""".split()
assert power(example) == 198
assert life_support(example) == 230

with open("input.txt") as f:
    report = f.read().split()

print("Part 1:", power(report))
print("Part 2:", life_support(report))
