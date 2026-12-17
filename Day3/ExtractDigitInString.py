string1 = input("Enter Anything:")
print(string1)
digits = ""
for i in string1:
    if i.isdigit():
        digits=digits+i
              
print(digits)