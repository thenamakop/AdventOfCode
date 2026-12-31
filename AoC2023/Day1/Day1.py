# Day 1: Trebuchet?!
#
# Every line of letters and digits hides a two digit number: its first digit
# followed by its last one. Add those numbers up over all the lines.
#
# Part 1: keep only the digits in a line and take the two ends.
#
# Part 2: words like "seven" count too. They can share letters ("oneight" is a 1
# and then an 8), so look for a digit or a word starting at every position
# instead of swapping words out one by one.


WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def find_digits(line, spelled):
    found = []
    for i, c in enumerate(line):
        if c.isdigit():
            found.append(c)
        elif spelled:
            # does one of the number words start right here?
            for value, word in enumerate(WORDS, 1):
                if line.startswith(word, i):
                    found.append(str(value))
    return found


def calibration(text, spelled=False):
    total = 0
    for line in text.split():
        digits = find_digits(line, spelled)
        # a line with one digit uses it twice, so 7 becomes 77
        total += int(digits[0] + digits[-1])
    return total


example = """
1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet
"""

assert calibration(example) == 142

spelled_example = """
two1nine
eightwothree
abcone2threexyz
xtwone3four
4nineeightseven2
zoneight234
7pqrstsixteen
"""

assert calibration(spelled_example, spelled=True) == 281

with open("input.txt") as f:
    document = f.read()

print("Part 1:", calibration(document))
print("Part 2:", calibration(document, spelled=True))
