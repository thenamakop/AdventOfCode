def run(lines, width=50, height=6):
    screen = [["."] * width for _ in range(height)]
    for line in lines:
        words = line.split()
        if words[0] == "rect":
            a, b = map(int, words[1].split("x"))
            for row in screen[:b]:
                row[:a] = "#" * a
            continue
        i = int(words[2].split("=")[1])
        n = int(words[4])
        if words[1] == "row":
            screen[i] = screen[i][-n:] + screen[i][:-n]
        else:
            col = [row[i] for row in screen]
            for row, pixel in zip(screen, col[-n:] + col[:-n]):
                row[i] = pixel
    return ["".join(row) for row in screen]

example = ["rect 3x2", "rotate column x=1 by 1", "rotate row y=0 by 4", "rotate column x=1 by 1"]
assert run(example, 7, 3) == [".#..#.#", "#.#....", ".#....."]

with open("input.txt") as f:
    screen = run(f.read().splitlines())

print("Part 1:", sum(row.count("#") for row in screen))
