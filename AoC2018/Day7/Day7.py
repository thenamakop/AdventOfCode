# Steps with prerequisites, and we want the order they get done in. Keep what
# each step is still waiting for, and always take the first letter that is
# waiting for nothing.

import re

def parse(text):
    waiting = {}
    for first, then in re.findall(r"Step (\w) .* step (\w)", text):
        waiting.setdefault(first, set())
        waiting.setdefault(then, set()).add(first)
    return waiting

def order(waiting):
    done = ""
    while len(done) < len(waiting):
        done += min(s for s in waiting if s not in done and waiting[s] <= set(done))
    return done

example = "".join(f"Step {a} must be finished before step {b} can begin.\n"
                  for a, b in ["CA", "CF", "AB", "AD", "BE", "DE", "FE"])
assert order(parse(example)) == "CABDFE"

with open("input.txt") as f:
    waiting = parse(f.read())

print("Part 1:", order(waiting))
