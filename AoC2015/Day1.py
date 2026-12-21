input_str = open("input.txt").read().strip()

floor = 0
basement_pos = 0
for i, char in enumerate(input_str, 1):
    floor += 1 if char == "(" else -1 if char == ")" else 0
    if floor == -1 and basement_pos == 0:
        basement_pos = i  # shortcut: first hit only, safe since positions start at 1

print("part 1:", floor)
print("part 2:", basement_pos)
