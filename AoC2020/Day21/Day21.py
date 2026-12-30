# Foods list ingredients in an unknown language and some of their allergens. Each
# allergen sits in one ingredient, so it must be among those shared by every food
# that names it. Part 1 counts how often all the other ingredients appear. Part 2
# settles any allergen with one suspect left until all are known, then lists the
# ingredients in allergen order.

def parse(text):
    foods = []
    for line in text.strip().splitlines():
        ingredients, allergens = line.rstrip(")").split(" (contains ")
        foods.append((ingredients.split(), allergens.split(", ")))
    return foods

def suspects(foods):
    could = {}
    for ingredients, allergens in foods:
        for allergen in allergens:
            # the culprit has to be in every food that lists this allergen
            could[allergen] = could.get(allergen, set(ingredients)) & set(ingredients)
    return could

def safe_count(foods):
    # any ingredient that could hold an allergen
    risky = set().union(*suspects(foods).values())
    return sum(name not in risky for ingredients, _ in foods for name in ingredients)

def dangerous(foods):
    could = suspects(foods)
    found = {}
    while len(found) < len(could):
        for allergen, names in could.items():
            left = names - set(found.values())
            if len(left) == 1:
                found[allergen] = left.pop()
    return ",".join(found[allergen] for allergen in sorted(found))

example = parse("""mxmxvkd kfcds sqjhc nhms (contains dairy, fish)
trh fvjkl sbzzf mxmxvkd (contains dairy)
sqjhc fvjkl (contains soy)
sqjhc mxmxvkd sbzzf (contains fish)""")
assert safe_count(example) == 5
assert dangerous(example) == "mxmxvkd,sqjhc,fvjkl"

with open("input.txt") as f:
    foods = parse(f.read())

print("Part 1:", safe_count(foods))
print("Part 2:", dangerous(foods))
