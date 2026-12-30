# Evaluate sums where + and * don't follow the usual order, and add up the
# results. Keep a stack of numbers and one of operators: before pushing an
# operator, apply any waiting one that ranks at least as high. Part 1 gives
# both the same rank, so it simply runs left to right; part 2 ranks + higher.

import re

def evaluate(line, rank):
    numbers, waiting = [], []

    def apply():
        a, b = numbers.pop(), numbers.pop()
        numbers.append(a + b if waiting.pop() == "+" else a * b)

    for token in re.findall(r"\d+|[+*()]", line):
        # numbers wait on one pile, + and * on another
        if token.isdigit():
            numbers.append(int(token))
        elif token == "(":
            waiting.append(token)
        elif token == ")":
            # finish everything inside the brackets first
            while waiting[-1] != "(":
                apply()
            waiting.pop()
        else:
            while waiting and waiting[-1] != "(" and rank[waiting[-1]] >= rank[token]:
                apply()
            waiting.append(token)
    while waiting:
        apply()
    return numbers[0]

equal = {"+": 1, "*": 1}
plus_first = {"+": 2, "*": 1}
assert evaluate("1 + 2 * 3 + 4 * 5 + 6", equal) == 71
assert evaluate("2 * 3 + (4 * 5)", equal) == 26
assert evaluate("((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2", equal) == 13632
assert evaluate("2 * 3 + (4 * 5)", plus_first) == 46
assert evaluate("((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2", plus_first) == 23340

with open("input.txt") as f:
    homework = f.read().splitlines()

print("Part 1:", sum(evaluate(line, equal) for line in homework))
print("Part 2:", sum(evaluate(line, plus_first) for line in homework))
