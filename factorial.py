def factorial(x):
    if x==1:
        return x
    else:
        return x* (factorial(x-1))
x=int(input("Give a number you want the factorial of"))
print(factorial(x))