# The input is a log of someone walking round a filesystem with cd and ls. Keep
# track of which folders you're inside, and every time a file is listed, add its
# size to all of them. That gives every folder's total in one pass.
# Part 1 adds up the small folders. Part 2 needs 30000000 free out of 70000000,
# so find the smallest folder that frees enough.

def sizes(log):
    totals = {}
    # the folders we're currently inside, outermost first, as full paths
    inside = []
    for line in log.strip().split("\n"):
        words = line.split()
        if words[:2] == ["$", "cd"]:
            if words[2] == "..":
                inside.pop()
            else:
                # use the whole path, since folder names repeat
                inside.append((inside[-1] if inside else "") + words[2] + "/")
                totals.setdefault(inside[-1], 0)
        elif words[0].isdigit():
            # a file counts towards every folder around it
            for folder in inside:
                totals[folder] += int(words[0])
    return list(totals.values())

def small(folders):
    return sum(size for size in folders if size <= 100000)

def to_delete(folders):
    # the biggest total is the outermost folder, which is everything in use
    needed = 30000000 - (70000000 - max(folders))
    return min(size for size in folders if size >= needed)

example = """$ cd /
$ ls
dir a
14848514 b.txt
8504156 c.dat
dir d
$ cd a
$ ls
dir e
29116 f
2557 g
62596 h.lst
$ cd e
$ ls
584 i
$ cd ..
$ cd ..
$ cd d
$ ls
4060174 j
8033020 d.log
5626152 d.ext
7214296 k"""
assert small(sizes(example)) == 95437
assert to_delete(sizes(example)) == 24933642

with open("input.txt") as f:
    folders = sizes(f.read())

print("Part 1:", small(folders))
print("Part 2:", to_delete(folders))
