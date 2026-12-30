# Which particle stays closest to the centre? No need to tick through time:
# after t steps it sits at p + v*t + a*t*(t+1)/2, so compare them all at a huge
# t.
# Part 2 removes colliding particles, which does need ticking. Collisions
# happen early, so 1000 ticks is plenty.

import re
from collections import Counter

def parse(text):
    particles = []
    for line in text.strip().split("\n"):
        n = [int(x) for x in re.findall(r"-?\d+", line)]
        particles.append((n[0:3], n[3:6], n[6:9]))
    return particles

def distance(particle, t):
    # work out where it will be after t ticks without stepping there
    return sum(abs(p + v * t + a * t * (t + 1) // 2) for p, v, a in zip(*particle))

def nearest(particles):
    return min(range(len(particles)), key=lambda i: distance(particles[i], 10**9))

example = parse("""p=<3,0,0>, v=<2,0,0>, a=<-1,0,0>
p=<4,0,0>, v=<0,0,0>, a=<-2,0,0>""")
assert distance(example[1], 3) == 8
assert nearest(example) == 0

def survivors(particles, ticks=1000):
    alive = [(list(p), list(v), a) for p, v, a in particles]
    for _ in range(ticks):
        for p, v, a in alive:
            for i in range(3):
                # speed changes first, then position
                v[i] += a[i]
                p[i] += v[i]
        spots = Counter(tuple(p) for p, v, a in alive)
        # throw away any that share a spot
        alive = [x for x in alive if spots[tuple(x[0])] == 1]
    return len(alive)

crash = parse("""p=<-6,0,0>, v=<3,0,0>, a=<0,0,0>
p=<-4,0,0>, v=<2,0,0>, a=<0,0,0>
p=<-2,0,0>, v=<1,0,0>, a=<0,0,0>
p=<3,0,0>, v=<-1,0,0>, a=<0,0,0>""")
assert survivors(crash) == 1

with open("input.txt") as f:
    particles = parse(f.read())

print("Part 1:", nearest(particles))
print("Part 2:", survivors(particles))
