total_sq_ft = 0
total_ribbon = 0

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line: continue

        dims = sorted(map(int, line.split('x')))
        l, w, h = dims
        # surface area = 2*l*w + 2*w*h + 2*h*l
        # slack = area of smallest side (l*w since sorted)
        total_sq_ft += 2*l*w + 2*w*h + 2*h*l + l*w
        total_ribbon += (2 * l + 2 * w) + (l * w * h)

print("Part 1:", total_sq_ft)
print("Part 2:", total_ribbon)