# Snailfish numbers are pairs nested inside pairs. Adding two makes a new pair,
# which is then tidied up: a pair sitting inside four others explodes into its
# neighbours, and a number of 10 or more splits into a pair. Add the whole list
# in order and find the magnitude (3 times the left plus 2 times the right).
# Exploding only cares about the numbers to the left and right, so keep each
# number as a flat list of [value, depth] and the neighbours are just next door.
# Part 2 wants the biggest magnitude from adding any two different numbers. The
# order matters, so try every pair both ways round.

from itertools import permutations

def parse(line):
    number = []
    depth = 0
    for c in line:
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
        elif c != ",":
            number.append([int(c), depth])
    return number

def explode(number):
    for i, (value, depth) in enumerate(number):
        # too deeply nested: pass both values to the neighbours and leave a 0
        if depth > 4:
            if i > 0:
                number[i - 1][0] += value
            if i + 2 < len(number):
                number[i + 2][0] += number[i + 1][0]
            number[i:i + 2] = [[0, depth - 1]]
            return True
    return False

def split(number):
    for i, (value, depth) in enumerate(number):
        # too big: break it into two halves
        if value >= 10:
            number[i:i + 1] = [[value // 2, depth + 1], [(value + 1) // 2, depth + 1]]
            return True
    return False

def add(a, b):
    # joining two numbers puts everything one level deeper
    number = [[value, depth + 1] for value, depth in a + b]
    while explode(number) or split(number):
        pass
    return number

def total(numbers):
    result = numbers[0]
    for number in numbers[1:]:
        result = add(result, number)
    return result

def magnitude(number):
    # two neighbours at the same depth with nothing left to join are a pair
    stack = []
    for value, depth in number:
        while stack and stack[-1][1] == depth:
            value = 3 * stack.pop()[0] + 2 * value
            depth -= 1
        stack.append((value, depth))
    return stack[0][0]

def best_pair(numbers):
    # try every two numbers, in both orders
    return max(magnitude(add(a, b)) for a, b in permutations(numbers, 2))

def read(text):
    return [parse(line) for line in text.split()]

assert magnitude(parse("[[1,2],[[3,4],5]]")) == 143
assert add(parse("[[[[4,3],4],4],[7,[[8,4],9]]]"), parse("[1,1]")) == parse("[[[[0,7],4],[[7,8],[6,0]]],[8,1]]")
assert total(read("[1,1] [2,2] [3,3] [4,4] [5,5] [6,6]")) == parse("[[[[5,0],[7,4]],[5,5]],[6,6]]")

example = read("""
[[[0,[5,8]],[[1,7],[9,6]]],[[4,[1,2]],[[1,4],2]]]
[[[5,[2,8]],4],[5,[[9,9],0]]]
[6,[[[6,2],[5,6]],[[7,6],[4,7]]]]
[[[6,[0,7]],[0,9]],[4,[9,[9,0]]]]
[[[7,[6,4]],[3,[1,3]]],[[[5,5],1],9]]
[[6,[[7,3],[3,2]]],[[[3,8],[5,7]],4]]
[[[[5,4],[7,7]],8],[[8,3],8]]
[[9,3],[[9,9],[6,[4,9]]]]
[[2,[[7,7],7]],[[5,8],[[9,3],[0,2]]]]
[[[[5,2],5],[8,[3,7]]],[[5,[7,5]],[4,4]]]
""")
assert magnitude(total(example)) == 4140
assert best_pair(example) == 3993

with open("input.txt") as f:
    numbers = read(f.read())

print("Part 1:", magnitude(total(numbers)))
print("Part 2:", best_pair(numbers))
