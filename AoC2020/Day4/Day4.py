# Check a batch of passports. Records are split by blank lines and hold key:value
# pairs, so each one becomes a dict. Part 1 only asks that every field except cid
# is there. Part 2 also checks each value, with one small rule per field.

import re

def between(low, high):
    return lambda value: value.isdigit() and low <= int(value) <= high

def height(value):
    number, unit = value[:-2], value[-2:]
    # allowed heights depend on whether it is in cm or inches
    if unit == "cm":
        return between(150, 193)(number)
    return unit == "in" and between(59, 76)(number)

def matches(pattern):
    return lambda value: re.fullmatch(pattern, value) is not None

RULES = {
    "byr": between(1920, 2002),
    "iyr": between(2010, 2020),
    "eyr": between(2020, 2030),
    "hgt": height,
    "hcl": matches(r"#[0-9a-f]{6}"),
    "ecl": matches(r"amb|blu|brn|gry|grn|hzl|oth"),
    "pid": matches(r"\d{9}"),
}

def parse(text):
    # turn each passport into a lookup of field and value
    return [dict(pair.split(":") for pair in block.split())
            for block in text.split("\n\n")]

def complete(passport):
    return RULES.keys() <= passport.keys()

def valid(passport):
    # all fields present, and each one passes its own check
    return complete(passport) and all(rule(passport[key]) for key, rule in RULES.items())

example = parse("""ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
byr:1937 iyr:2017 cid:147 hgt:183cm

iyr:2013 ecl:amb cid:350 eyr:2023 pid:028048884
hcl:#cfa07d byr:1929

hcl:#ae17e1 iyr:2013
eyr:2024
ecl:brn pid:760753108 byr:1931
hgt:179cm

hcl:#cfa07d eyr:2025 pid:166559648
iyr:2011 ecl:brn hgt:59in""")
assert sum(map(complete, example)) == 2

bad = parse("""eyr:1972 cid:100
hcl:#18171d ecl:amb hgt:170 pid:186cm iyr:2018 byr:1926

iyr:2019
hcl:#602927 eyr:1967 hgt:170cm
ecl:grn pid:012533040 byr:1946

hcl:dab227 iyr:2012
ecl:brn hgt:182cm pid:021572410 eyr:2020 byr:1992 cid:277

hgt:59cm ecl:zzz
eyr:2038 hcl:74454a iyr:2023
pid:3556412378 byr:2007""")
good = parse("""pid:087499704 hgt:74in ecl:grn iyr:2012 eyr:2030 byr:1980
hcl:#623a2f

eyr:2029 ecl:blu cid:129 byr:1989
iyr:2014 pid:896056539 hcl:#a97842 hgt:165cm

hcl:#888785
hgt:164cm byr:2001 iyr:2015 cid:88
pid:545766238 ecl:hzl
eyr:2022

iyr:2010 hgt:158cm hcl:#b6652a ecl:blu byr:1944 eyr:2021 pid:093154719""")
assert not any(map(valid, bad))
assert all(map(valid, good))

with open("input.txt") as f:
    passports = parse(f.read())

print("Part 1:", sum(map(complete, passports)))
print("Part 2:", sum(map(valid, passports)))
