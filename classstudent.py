# Class Student (starter, activity 1, DSCM2L3). Python 3 standard library only.
# Run: python class_student.py  (or paste into one Google Colab cell and press Run)
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 4. Do them in order
# and run the file after each one. It already runs now; each TODO changes what it prints.
# Errors appear at the bottom of the terminal (or under the Colab cell); read the last line first.


# (given) A: the class keyword makes a blueprint called Student.
class Student:
    # (given) B: this print is in the class body. Python runs the body ONCE, when it reads
    # the class, not each time an object is made. Count how often you see this line.
    print("Python read the Student blueprint.")
    school = "Sunrise School" 
    grade= 10
    print("Class variable grade =", grade)       # (given) C: a class variable, shared by every Student
    # TODO 1: inside the class, add a second class variable called
    #   grade with the value 10, then print "Class variable grade =" and grade.
    #   Check: "Class variable grade: 10" appears straight after the blueprint line.

# TODO 2: create two Student objects called anna and ryan
#   (call the class like a function, with empty brackets).
#   Check: the type line says <class '__main__.Student'> and the blueprint line is still printed once.
anna = Student()
ryan= Student()  # (given) placeholder: replace this line
print("anna is a", type(anna))                                 # (given) D

# TODO 3: print anna's school and ryan's grade with the
#   dot (object.variable). 
print(anna.grade) 
print(ryan.grade)
x=int(input("New class grade?"))
y=int(input("New class grade?"))
          #Then ask with int(input("New class grade? ")) (type 11), set that grade on the CLASS and print both grades.
anna.grade=x
ryan.grade=y
#   Check: "After changing the class grade: anna 11 | ryan 11" (both objects share it).
print("Shared values: not read yet")  # (given) placeholder: replace this line

# TODO 4: set grade on the object anna
#   only, to 12, then print anna's grade, ryan's grade and Student.grade.
print(anna.grade)
print(ryan.grade)
print(Student.grade)
#   Check: "anna 12 | ryan 11 | Student 11" (anna now has her own grade; the class is unchanged).