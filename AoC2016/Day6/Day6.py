from collections import Counter

def decode(words):
    return "".join(Counter(col).most_common(1)[0][0] for col in zip(*words))

example = """eedadn drvtee eandsr raavrd atevrs tsrnev sdttsa rasrtv
nssdts ntnada svetve tesnvt vntsnd vrdear dvrsen enarar""".split()
assert decode(example) == "easter"

with open("input.txt") as f:
    words = f.read().split()

print("Part 1:", decode(words))
