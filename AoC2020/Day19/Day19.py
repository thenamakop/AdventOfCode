# Count the messages that match rule 0 of a small grammar. For a rule and a start
# position, collect every position where a match could end; a message passes if
# rule 0 can end exactly at its last letter. Part 2 makes rules 8 and 11 loop,
# which needs no new code: every step eats a letter, so the recursion still ends.

def parse(text):
    top, bottom = text.strip().split("\n\n")
    rules = {}
    for line in top.splitlines():
        number, body = line.split(": ")
        if body.startswith('"'):
            rules[number] = body[1]
        else:
            rules[number] = [option.split() for option in body.split(" | ")]
    return rules, bottom.splitlines()

def ends(rules, number, message, start):
    rule = rules[number]
    # a single letter: does the message have it at this spot?
    if isinstance(rule, str):
        return {start + 1} if message[start:start + 1] == rule else set()
    found = set()
    # try each way of writing this rule, one piece after another
    for option in rule:
        spots = {start}
        for part in option:
            spots = {end for spot in spots for end in ends(rules, part, message, spot)}
        found |= spots
    return found

def matches(rules, messages):
    return sum(len(message) in ends(rules, "0", message, 0) for message in messages)

example = """0: 4 1 5
1: 2 3 | 3 2
2: 4 4 | 5 5
3: 4 5 | 5 4
4: "a"
5: "b"

ababbb
bababa
abbbab
aaabbb
aaaabbb"""
assert matches(*parse(example)) == 2

loops = {"8": [["42"], ["42", "8"]], "11": [["42", "31"], ["42", "11", "31"]]}
tiny = {"0": [["8", "11"]], "8": [["42"]], "11": [["42", "31"]], "42": "a", "31": "b"}
assert matches(tiny, ["aab", "aaabb"]) == 1
assert matches({**tiny, **loops}, ["aab", "aaabb", "ab"]) == 2

with open("input.txt") as f:
    rules, messages = parse(f.read())

print("Part 1:", matches(rules, messages))
print("Part 2:", matches({**rules, **loops}, messages))
