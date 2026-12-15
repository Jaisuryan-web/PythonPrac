'''num = input("Enter a Number:")
digits = len(num)
print(digits)'''

num = input("Enter a Number: ")
digits = len(num.replace("-", ""))
print(digits)  
