total_sq_ft = 0
with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line: continue

        dims = sorted(map(int, line.split('x')))
        l, w, h = dims
        # surface area = 2*l*w + 2*w*h + 2*h*l
        # slack = area of smallest side (l*w since sorted)
        total_sq_ft += 2*l*w + 2*w*h + 2*h*l + l*w
print(total_sq_ft)