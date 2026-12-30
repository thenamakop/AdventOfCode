# Seven segment displays with their wires crossed. Each line lists the ten
# patterns one display makes, then the four digits it is currently showing.
# Part 1 counts the outputs that are a 1, 4, 7 or 8. Those are the only digits
# lit by 2, 4, 3 and 7 segments, so the length of the word is enough.
# Part 2 decodes every output. Across the ten patterns, count how often each
# wire appears, then add up those counts over the wires of one pattern. That
# total is different for all ten digits, and crossing the wires can't change it,
# so work it out once on a working display and look each output up.

def easy(lines):
    total = 0
    for line in lines:
        # the four digits shown are after the | sign
        output = line.split("|")[1].split()
        total += sum(len(word) in (2, 3, 4, 7) for word in output)
    return total

def scores(patterns, words):
    # give each pattern a score based on how common its wires are
    seen = "".join(patterns)
    return [sum(seen.count(wire) for wire in word) for word in words]

WORKING = "abcefg cf acdeg acdfg bcdf abdfg abdefg acf abcdefg abcdfg".split()
DIGITS = {score: i for i, score in enumerate(scores(WORKING, WORKING))}
assert len(DIGITS) == 10

def decode(line):
    patterns, output = (half.split() for half in line.split("|"))
    number = 0
    # glue the four digits together into one number
    for score in scores(patterns, output):
        number = number * 10 + DIGITS[score]
    return number

first = ("acedgfb cdfbe gcdfa fbcad dab cefabd cdfgeb eafb cagedb ab | "
         "cdfeb fcadb cdfeb cdbaf")
assert decode(first) == 5353

example = """be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb |
fdgacbe cefdb cefbgd gcbe
edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec |
fcgedb cgb dgebacf gc
fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef |
cg cg fdcagb cbg
fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega |
efabcd cedba gadfec cb
aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga |
gecf egdcabf bgf bfgea
fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf |
gebdcfa ecba ca fadegcb
dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf |
cefg dcbef fcge gbcadfe
bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd |
ed bcgafe cdgba cbgef
egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg |
gbdfcae bgc cg cgb
gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc |
fgae cfgab fg bagce""".replace("|\n", "| ").split("\n")
assert easy(example) == 26
assert sum(map(decode, example)) == 61229

with open("input.txt") as f:
    lines = f.read().strip().split("\n")

print("Part 1:", easy(lines))
print("Part 2:", sum(map(decode, lines)))
