# The input is one long string of letters. Find the first place where the last
# few letters are all different, and report how far in you had to read. A set
# drops repeats, so a window with no repeats keeps its full size.
# Part 1 looks at 4 letters at a time and Part 2 looks at 14.

def marker(stream, size):
    # end is how many letters have been read so far
    for end in range(size, len(stream) + 1):
        if len(set(stream[end - size:end])) == size:
            return end

# the examples from the puzzle, with both answers
for stream, packet, message in [
    ("mjqjpqmgbljsphdztnvjfqwrcgsmlb", 7, 19),
    ("bvwbjplbgvbhsrlpgdmjqwftvncz", 5, 23),
    ("nppdvjthqldpwncqszvftbrmjlhg", 6, 23),
    ("nznrnfrfntjfmvfwmzdfjlvtqnbhcprsg", 10, 29),
    ("zcfzfwzzqfrljwzlrfnpqdbhtmscgvjw", 11, 26),
]:
    assert marker(stream, 4) == packet
    assert marker(stream, 14) == message

with open("input.txt") as f:
    signal = f.read().strip()

print("Part 1:", marker(signal, 4))
print("Part 2:", marker(signal, 14))
