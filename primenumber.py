x=int(input("Give me a number"))
i=2
while i<=x: 
    if x%i!=0:
        i+=1
    elif i==x:
        print("is prime")
        break
    else:
        print("not prime")
        break

