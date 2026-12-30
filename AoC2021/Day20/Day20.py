# Clean up a black and white image. Each new pixel is found by reading the 3x3
# square around it as a 9 bit number and looking that place up in a 512 long
# rule. The image goes on forever in every direction. Count the lit pixels after
# two rounds.
# The catch: the empty space far away changes too (in the real input it blinks
# on and off), so remember what it currently is and use it for anything off the
# edge. The picture grows by one pixel on each side every round.
# Part 2 does 50 rounds instead, which the same code manages.

def enhance(rule, image, times):
    outside = "."
    for _ in range(times):
        width = len(image[0])
        # pad the picture with a border of whatever is out there
        blank = outside * (width + 4)
        big = [blank, blank] + [outside * 2 + row + outside * 2 for row in image] + [blank, blank]
        image = []
        for y in range(1, len(big) - 1):
            row = ""
            for x in range(1, width + 3):
                # the 3 by 3 block around this pixel, read as a binary number
                square = big[y - 1][x - 1:x + 2] + big[y][x - 1:x + 2] + big[y + 1][x - 1:x + 2]
                row += rule[int(square.replace(".", "0").replace("#", "1"), 2)]
            image.append(row)
        # the endless background can change too
        outside = rule[0] if outside == "." else rule[511]
    return image

def lit(image):
    return sum(row.count("#") for row in image)

def read(name):
    with open(name) as f:
        rule, grid = f.read().strip().split("\n\n")
    return rule, grid.split("\n")

assert lit(enhance(*read("example.txt"), 2)) == 35
assert lit(enhance(*read("example.txt"), 50)) == 3351

rule, image = read("input.txt")
print("Part 1:", lit(enhance(rule, image, 2)))
print("Part 2:", lit(enhance(rule, image, 50)))
