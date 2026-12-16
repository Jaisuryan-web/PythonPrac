# 18 . simple calculator using match case 
import math

a = float(input("Enter the first number : "))
b = float(input("Enter the second number : "))
c = int(input("Enter the case number : "))

match c:
    case 1 :
        result = a + b
    case 2 :
        result = a - b
    case 3 :
        result = round(a, int(b))
    case 4 :
        result = math.pow(a, b)
    case 5 :
        result = a * b
    case 6 :
        result = min(a, b)
    case 7 :
        result = max(a, b)
    case 8 :
        result = divmod(a, b)
    case _:
        result = "Invalid case selection"

print("The value is : ", result)