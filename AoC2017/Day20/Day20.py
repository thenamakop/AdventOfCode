# No need to tick through time: after t steps a particle is at
# p + v*t + a*t*(t+1)/2, so just look at which one is nearest for a huge t.
# Collisions do need ticking. They all happen early, so 1000 ticks is plenty:
# move everyone, then drop any particle that shares its spot with another.

import re
from collections import Counter

def parse(text):
    particles = []
    for line in text.strip().split("\n"):
        n = [int(x) for x in re.findall(r"-?\d+", line)]
        particles.append((n[0:3], n[3:6], n[6:9]))
    return particles

def distance(particle, t):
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
                v[i] += a[i]
                p[i] += v[i]
        spots = Counter(tuple(p) for p, v, a in alive)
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
