# No need to tick through time: after t steps a particle is at
# p + v*t + a*t*(t+1)/2, so just look at which one is nearest for a huge t.

import re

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

with open("input.txt") as f:
    particles = parse(f.read())

print("Part 1:", nearest(particles))
