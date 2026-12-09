x= int(input("Enter a number: "))
digits = str(x)
power = len(digits)
total = sum(int(digit) ** power for digit in digits)
if total == x:
    print(f"{x} is an Armstrong number.")
else:
    print(f"{x} is not an Armstrong number.")
