# Lines of nested brackets, all of them broken. A corrupted line closes a chunk
# with the wrong kind of bracket.
# Keep a stack of the closers still owed. An opener pushes its partner, and a
# closer must match the top of the stack. Part 1 scores the first one that
# doesn't, and adds those scores up.
# Part 2 throws those lines away and finishes the rest. What is left on the
# stack, read backwards, is exactly what is missing. Score each ending in base 5
# and take the middle one.

PAIRS = {"(": ")", "[": "]", "{": "}", "<": ">"}
BAD = {")": 3, "]": 57, "}": 1197, ">": 25137}

def check(line):
    owed = []
    # opening brackets add to the to-do list, closing ones must match the last entry
    for c in line:
        if c in PAIRS:
            owed.append(PAIRS[c])
        elif c != owed.pop():
            return c, owed
    return None, owed

def syntax_score(lines):
    wrong = [check(line)[0] for line in lines]
    return sum(BAD[c] for c in wrong if c)

def finish_score(lines):
    scores = []
    for line in lines:
        wrong, owed = check(line)
        # broken lines don't count here
        if wrong:
            continue
        score = 0
        for c in reversed(owed):
            score = score * 5 + " )]}>".index(c)
        scores.append(score)
    # the answer is the middle score
    return sorted(scores)[len(scores) // 2]

example = """[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]""".split()
assert syntax_score(example) == 26397
assert finish_score(example) == 288957

with open("input.txt") as f:
    lines = f.read().split()

print("Part 1:", syntax_score(lines))
print("Part 2:", finish_score(lines))
