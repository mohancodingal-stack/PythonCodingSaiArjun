def add(a,b):
    return (a+b)

def sub(a,b):
    return(a-b)

def mult(a,b):
    return(a*b)

def div(a,b):
    return(a/b)
a=int(input("Give first number"))
b=int(input("Give second number"))
op=int(input("which operation, 1 for add, 2 for subtract, 3 for multiply, 4 for divide"))
if op==1:
    print(add(a,b))
elif op==2:
    print(sub(a,b))
elif op==3:
    print(mult(a,b))
elif op==4:
    print(div(a,b))
else:
    print("Error")
