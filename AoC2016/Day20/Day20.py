def parse(lines):
    return sorted(tuple(map(int, line.split("-"))) for line in lines)

def lowest(ranges):
    ip = 0
    for low, high in ranges:
        if low > ip:
            break
        ip = max(ip, high + 1)
    return ip

assert lowest(parse(["5-8", "0-2", "4-7"])) == 3

with open("input.txt") as f:
    ranges = parse(f.read().split())

print("Part 1:", lowest(ranges))
