# A map saying which object circles which, all leading back to one centre. Part 1
# counts every direct and indirect orbit, which is just each object's number of
# steps to the centre, added up.
# Part 2 wants the fewest hops to get from what you orbit to what Santa orbits.
# Both chains run to the centre, so drop the part they share and count the rest.

def parse(text):
    return {body: centre for centre, body in (line.split(")") for line in text.split())}

def chain(parent, body):
    path = []
    # follow "orbits around" links back to the centre
    while body in parent:
        body = parent[body]
        path.append(body)
    return path

def total_orbits(parent):
    # every object counts one for each thing above it
    return sum(len(chain(parent, body)) for body in parent)

def transfers(parent):
    # the hops that are in one path but not the other
    return len(set(chain(parent, "YOU")) ^ set(chain(parent, "SAN")))

example = "COM)B B)C C)D D)E E)F B)G G)H D)I E)J J)K K)L"
assert total_orbits(parse(example)) == 42
assert transfers(parse(example + " K)YOU I)SAN")) == 4

with open("input.txt") as f:
    parent = parse(f.read())

print("Part 1:", total_orbits(parent))
print("Part 2:", transfers(parent))
