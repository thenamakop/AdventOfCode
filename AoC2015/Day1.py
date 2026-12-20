input_str = open("input.txt").read().strip()

floor = 0
for char in input_str:
    if char == "(":
        floor += 1
    elif char == ")":
        floor -= 1

print(floor)
