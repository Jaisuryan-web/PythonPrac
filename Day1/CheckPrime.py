n = int(input("Enter a number: "))
factors = 0
for i in range(1, n + 1):
    if n % i == 0:
        factors += 1
if factors == 2:
    print("Prime")
elif n<2:
    print("Invalid Number")
else:
    print("Not Prime")
