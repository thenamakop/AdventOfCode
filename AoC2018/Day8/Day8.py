# A flat list of numbers that describes a tree: each node is a child count, a
# metadata count, the children, then the metadata. Reading it recursively from
# one shared iterator rebuilds the tree. Part 1 adds up all the metadata.
# In part 2 the metadata of a node with children picks which children to add up
# (counting from 1, ignoring ones that don't exist).

def read(numbers):
    children, entries = next(numbers), next(numbers)
    # read the children first; the extra numbers come after them
    kids = [read(numbers) for _ in range(children)]
    return kids, [next(numbers) for _ in range(entries)]

def parse(text):
    return read(map(int, text.split()))

def metadata_sum(node):
    kids, meta = node
    return sum(meta) + sum(map(metadata_sum, kids))

def value(node):
    kids, meta = node
    if not kids:
        return sum(meta)
    worth = [value(kid) for kid in kids]
    # the extra numbers say which children to count
    return sum(worth[i - 1] for i in meta if 0 < i <= len(worth))

example = parse("2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2")
assert metadata_sum(example) == 138
assert value(example) == 66

with open("input.txt") as f:
    root = parse(f.read())

print("Part 1:", metadata_sum(root))
print("Part 2:", value(root))
