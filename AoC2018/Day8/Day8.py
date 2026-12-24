# A flat list of numbers that describes a tree: each node is a child count, a
# metadata count, the children, then the metadata. Reading it recursively from
# one shared iterator rebuilds the tree. Part 1 adds up all the metadata.

def read(numbers):
    children, entries = next(numbers), next(numbers)
    kids = [read(numbers) for _ in range(children)]
    return kids, [next(numbers) for _ in range(entries)]

def parse(text):
    return read(map(int, text.split()))

def metadata_sum(node):
    kids, meta = node
    return sum(meta) + sum(map(metadata_sum, kids))

example = parse("2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2")
assert metadata_sum(example) == 138

with open("input.txt") as f:
    root = parse(f.read())

print("Part 1:", metadata_sum(root))
