# Day 20: Pulse Propagation
#
# Modules wired together pass low and high pulses around every time a button is
# pushed. Flip-flops (%) toggle on a low pulse, conjunctions (&) send low only
# when everything feeding them last sent high.
#
# Part 1: act it out. Pulses are handled strictly in the order they were sent, so
# a queue does the job. Push 1000 times and multiply the lows by the highs.
#
# Part 2: how many pushes until rx gets a low? Far too many to act out. In the
# input rx hangs off one conjunction, fed by four separate loops of modules, so
# it only sends low when all four send high on the same push. Time each loop on
# its own and find the first push where they all line up.

from collections import deque
from math import lcm


def parse(text):
    modules = {}
    for line in text.strip().split("\n"):
        name, targets = line.split(" -> ")
        # the sign in front is the type, the broadcaster has none
        kind = name[0] if name[0] in "%&" else ""
        modules[name.lstrip("%&")] = (kind, targets.split(", "))
    return modules


def fresh_state(modules):
    # flip-flops start off
    on = {name: False for name, (kind, _) in modules.items() if kind == "%"}
    # conjunctions start by remembering a low from every input
    memory = {name: {} for name, (kind, _) in modules.items() if kind == "&"}
    for name, (_, targets) in modules.items():
        for target in targets:
            if target in memory:
                memory[target][name] = False
    return on, memory


def push(modules, on, memory):
    # hands back every pulse in order; False is low, True is high
    queue = deque([("button", False, "broadcaster")])
    while queue:
        source, high, name = queue.popleft()
        yield source, high, name
        # some names only ever receive, like output
        if name not in modules:
            continue

        kind, targets = modules[name]
        if kind == "%":
            if high:
                continue
            on[name] = not on[name]
            high = on[name]
        elif kind == "&":
            memory[name][source] = high
            high = not all(memory[name].values())
        for target in targets:
            queue.append((name, high, target))


def pulse_product(modules):
    on, memory = fresh_state(modules)
    counts = [0, 0]
    for _ in range(1000):
        for _, high, _ in push(modules, on, memory):
            counts[high] += 1
    return counts[0] * counts[1]


def presses_until_rx(modules):
    # the one conjunction in front of rx, and everything feeding it
    last = next(name for name, (_, targets) in modules.items() if "rx" in targets)
    feeders = [name for name, (_, targets) in modules.items() if last in targets]

    on, memory = fresh_state(modules)
    fired = {name: [] for name in feeders}
    presses = 0
    while any(len(times) < 2 for times in fired.values()):
        presses += 1
        for source, high, target in push(modules, on, memory):
            if high and target == last:
                fired[source].append(presses)

    # shortcut: this only works when each loop fires on a clean multiple, which
    # is how the puzzle inputs are built, so stop here if one ever doesn't
    assert all(times[1] == 2 * times[0] for times in fired.values())
    return lcm(*(times[0] for times in fired.values()))


simple = """
broadcaster -> a, b, c
%a -> b
%b -> c
%c -> inv
&inv -> a
"""

fancy = """
broadcaster -> a
%a -> inv, con
&inv -> b
%b -> con
&con -> output
"""

assert pulse_product(parse(simple)) == 32000000
assert pulse_product(parse(fancy)) == 11687500

with open("input.txt") as f:
    modules = parse(f.read())

print("Part 1:", pulse_product(modules))
print("Part 2:", presses_until_rx(modules))
