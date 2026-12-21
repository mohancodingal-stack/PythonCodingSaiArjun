# School Class Organiser (starter, DSCM2L1). Python 3 standard library only.
# Run: python school_class_organiser.py  (or paste into one Google Colab cell and press Run)
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 5. Do them in order
# and run the file after each one. It already runs now; each TODO changes what it prints.
# Errors appear at the bottom of the terminal (or under the Colab cell); read the last line first.

# (given) A. Step 1: a list of classmates in the order they joined.
classmates = ["Aiden", "Paula", "Ricky", "Sonia", "Dan"]
print("Class list:", classmates)

# Step 2: read the list without changing it.
# TODO 1: print how many students there are (len), the first and the last
#   name (index 0 and index -1) and the first three names (a slice).
#   Check: you see "Total students: 5", "First: Aiden | Last: Dan" and the first three names.
print(len(classmates))
print(classmates[0])
print(classmates[-1])
print(classmates[0:3])
print("Total students: ?")  # (given) placeholder: replace this line

# Step 3: change the list.
def remove_student(names, name):
    """Remove name only if it is in the list. O(n): 'in' and remove() each walk the list."""
    # TODO 2: if name is in names, remove it and return True;
    if name in names:
        classmates.remove(name)
        return True
    #   otherwise return False (so a missing name never crashes the program).
    else:
        return False
    #   Check: "Remove Kevin (not in class): False" and Dan is gone from the sorted list. 
    return False  # (given) placeholder: replace this line


classmates.append("Maria")                                    # (given) B: O(1), adds to the end
leaver = input("Which student leaves the class? ")
print("Remove", leaver + ":", remove_student(classmates, leaver))
print("Remove Kevin (not in class):", remove_student(classmates, "Kevin"))
classmates.sort()                                             # (given) C: O(n log n), A to Z
print("Sorted:", classmates)

# (given) D. Step 4: a dictionary, where each key is a label for one value.
teacher = {"name": "Mr. Smith", "subject": "Python", "experience": 5}
print("\nTeacher:", teacher)

# Step 5: read, update, add and remove keys.
# TODO 3: print the subject with square brackets, 
print(teacher[1])
# print the email with
#   get() and the default "Not found", set experience to 6, add the key "room" with the value
#   "Lab 2", then pop "experience".
#   Check: "Email: Not found", then the final dictionary has name, subject and room.
print("Updated teacher:", teacher)

# Step 6: two lists that line up, position by position.
roll_numbers = [1, 2, 3, 4, 5]                                 # (given) E
# TODO 4: build a dictionary called directory that maps each roll number
#   to the name at the same position in classmates (use zip, then dict).
#   Check: "Directory: {1: 'Aiden', 2: 'Maria', 3: 'Paula', 4: 'Ricky', 5: 'Sonia'}".
directory = {}  # (given) placeholder: replace this line
print("\nDirectory:", directory)


def find_by_roll(book, roll):
    """O(1) on average: a dictionary jumps straight to the key."""
    # TODO 5: return the name for roll, or the text "No student with that roll
    #   number" when roll is not a key (use get with a default).
    #   Check: "Roll 3: Paula" and "Roll 9: No student with that roll number".
    return "not written yet"  # (given) placeholder: replace this line


roll = int(input("Roll number to look up? "))
print(f"Roll {roll}:", find_by_roll(directory, roll))
print("Roll 9:", find_by_roll(directory, 9))                  # (given) F: edge case, missing key
empty_class = []                                              # (given) G: edge case, empty list
print("Empty class:", len(empty_class), empty_class[:3], remove_student(empty_class, "Dan"))
