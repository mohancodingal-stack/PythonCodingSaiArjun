# Recipe Explorer (starter, DSCM2L2). Python 3 standard library only.
# Run: python recipe_explorer.py  (or paste into one Google Colab cell and press Run)
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 5. Do them in order
# and run the file after each one. It already runs now; each TODO changes what it prints.
# Sets have no order, so this program prints them with sorted() to get the same order every run.

# (given) A. Step 1: two recipe cards as tuples: (name, cuisine, minutes, level). They never change.
pasta = ("Pasta Arrabiata", "Italian", 20, "Medium")
burrito = ("Veg Burrito", "Mexican", 45, "Hard")
all_recipes = (pasta, burrito)                     # (given) B: a tuple of tuples (nested)
print("Recipe 1:", pasta)

# Step 2: read the tuples without changing them.
# TODO 1: print the pasta name (index 0) and its level (index -1), the burrito cooking'
print(pasta[0])
print(burrito[-1])
#   time through all_recipes (two indexes), and the cuisine and minutes of pasta as a slice.
print(all_recipes[0][0])
#   Check: "Name: Pasta Arrabiata | Level: Medium", "Burrito time: 45" and "('Italian', 20)".
for i in pasta:
    print(i)

# Step 3: loop over a tuple.
print("Pasta card:")
# TODO 2: loop over pasta and print each detail on its own line after " -".
for i in pasta:
    print(i)
# (given) C. Step 4: ingredient lists as typed by a cook (garlic is typed twice).
pasta_list = ["tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"]
burrito_items = {"rice", "oregano", "garlic", "onion", "tomato", "spices"}
# TODO 3: make a set called pasta_items from pasta_list, so the duplicate garlic disappears.

#   Check: "Pasta items: 5 ['chilli', 'garlic', 'olive oil', 'pasta', 'tomato']".
pasta_items = set(pasta_list) 
print("Pasta items:", len(pasta_items), sorted(pasta_items))

# Step 5: change the set.
# TODO 4: ask for one ingredient with input("Add one ingredient to the pasta: "), 
ing=input("Add one ingredient to the pasta:")
pasta_items.add(ing)
# add the answer (type parmesan) to pasta_items, then discard "chilli" and discard "basil"
pasta_items.discard("chilli")
pasta_items.discard("basil")
#   ("basil" is not in the set: discard must not crash).
#   Check: "Updated pasta items: ['garlic', 'olive oil', 'parmesan', 'pasta', 'tomato']".
print("Updated pasta items:", sorted(pasta_items))

# Step 6: compare the two sets.
# TODO 5: make four sets: every_item (in either recipe), shared (in both), only_pasta
#   (in pasta but not burrito) and not_shared (in exactly one recipe).
#   Check: "Shared: ['garlic', 'tomato']" and "Only pasta: ['olive oil', 'parmesan', 'pasta']".
every_item = pasta_items&burrito_items
shared = pasta_items|burrito_items
only_pasta = pasta_items-burrito_items
not_shared = pasta_items^burrito_items
# (given) placeholder: replace this line
print("Every item:", sorted(every_item))
print("Shared:", sorted(shared))
print("Only pasta:", sorted(only_pasta))
print("Not shared:", sorted(not_shared))

# (given) D: edge cases.
print("Is garlic in pasta?", "garlic" in pasta_items)      # O(1) on average
print("Empty braces make a:", type({}).__name__, "| set() makes a:", type(set()).__name__)
print("Shared with an empty set:", pasta_items.intersection(set()))
