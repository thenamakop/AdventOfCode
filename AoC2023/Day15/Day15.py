# Day 15: Lens Library
#
# A long list of steps separated by commas, and a small homemade hash that turns
# any text into a number from 0 to 255.
#
# Part 1: hash every step and add the results up.
#
# Part 2: the steps add and remove lenses in 256 boxes, and the hash of the label
# picks the box. A Python dict per box behaves just like the slots do: new labels
# go on the end, a replaced one keeps its place, a removed one closes the gap.


def parse(text):
    return text.strip().split(",")


def hash_of(text):
    value = 0
    for char in text:
        # add the letter's code, times 17, keep what is left over from 256
        value = (value + ord(char)) * 17 % 256
    return value


def total(steps):
    return sum(hash_of(step) for step in steps)


def focusing_power(steps):
    boxes = [{} for _ in range(256)]
    for step in steps:
        if step.endswith("-"):
            label = step[:-1]
            # fine if there is no such lens in the box
            boxes[hash_of(label)].pop(label, None)
        else:
            label, length = step.split("=")
            boxes[hash_of(label)][label] = int(length)

    # box and slot numbers both count from 1 here
    return sum(box_number * slot * length
               for box_number, box in enumerate(boxes, 1)
               for slot, length in enumerate(box.values(), 1))


example = "rn=1,cm-,qp=3,cm=2,qp-,pc=4,ot=9,ab=5,pc-,pc=6,ot=7"

assert hash_of("HASH") == 52
assert total(parse(example)) == 1320
assert focusing_power(parse(example)) == 145

with open("input.txt") as f:
    steps = parse(f.read())

print("Part 1:", total(steps))
print("Part 2:", focusing_power(steps))
