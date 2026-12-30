# Turn the rows into columns and count the letters in each one. The message is
# the most common letter per column, part 2 the least common.

from collections import Counter

# the words are stacked up and read column by column
def decode(words, pick=0):
    # pick=0 is the most common letter in each column, -1 the least
    # go down each column and pick one letter from it
    return "".join(Counter(col).most_common()[pick][0] for col in zip(*words))

example = """eedadn drvtee eandsr raavrd atevrs tsrnev sdttsa rasrtv
nssdts ntnada svetve tesnvt vntsnd vrdear dvrsen enarar""".split()
assert decode(example) == "easter"
assert decode(example, -1) == "advent"

with open("input.txt") as f:
    words = f.read().split()

print("Part 1:", decode(words))
print("Part 2:", decode(words, -1))
