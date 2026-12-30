# Sort the blocked ranges and sweep upwards, remembering the first address not
# yet covered. The first gap is part 1; adding up every gap is part 2.

def parse(lines):
    return sorted(tuple(map(int, line.split("-"))) for line in lines)

def lowest(ranges):
    ip = 0
    # a gap before this range means we found a free address
    for low, high in ranges:
        if low > ip:
            break
        ip = max(ip, high + 1)
    return ip

def allowed(ranges, top=2**32 - 1):
    ip = total = 0
    for low, high in ranges:
        # count the free addresses before each blocked range
        total += max(0, low - ip)
        ip = max(ip, high + 1)
    # plus anything left above the last blocked range
    return total + top + 1 - ip

example = parse(["5-8", "0-2", "4-7"])
assert lowest(example) == 3
assert allowed(example, top=9) == 2

with open("input.txt") as f:
    ranges = parse(f.read().split())

print("Part 1:", lowest(ranges))
print("Part 2:", allowed(ranges))
