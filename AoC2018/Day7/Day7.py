# Steps with prerequisites, and we want the order they get done in. Keep what
# each step is still waiting for, and always take the first letter that is
# waiting for nothing.
# Part 2 shares the work between several workers. Hand ready steps to idle
# workers, jump to the moment the next one finishes, and repeat.

import re

def parse(text):
    waiting = {}
    # note what has to happen before each step
    for first, then in re.findall(r"Step (\w) .* step (\w)", text):
        waiting.setdefault(first, set())
        waiting.setdefault(then, set()).add(first)
    return waiting

def order(waiting):
    done = ""
    while len(done) < len(waiting):
        # take the first step (alphabetically) that has nothing left to wait for
        done += min(s for s in waiting if s not in done and waiting[s] <= set(done))
    return done

def build_time(waiting, workers, base):
    done = set()
    running = {}
    now = 0
    while len(done) < len(waiting):
        for step in sorted(waiting):
            # a step can start once everything before it is finished
            ready = step not in done and step not in running and waiting[step] <= done
            if ready and len(running) < workers:
                running[step] = now + base + ord(step) - ord("A") + 1
        # skip ahead to when the next worker finishes
        now = min(running.values())
        for step in [s for s, end in running.items() if end == now]:
            done.add(step)
            del running[step]
    return now

example = "".join(f"Step {a} must be finished before step {b} can begin.\n"
                  for a, b in ["CA", "CF", "AB", "AD", "BE", "DE", "FE"])
assert order(parse(example)) == "CABDFE"
assert build_time(parse(example), 2, 0) == 15

with open("input.txt") as f:
    waiting = parse(f.read())

print("Part 1:", order(waiting))
print("Part 2:", build_time(waiting, 5, 60))
