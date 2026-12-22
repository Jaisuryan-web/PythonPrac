str1 = input("Enter the sentence:")
print(str1)

res = ""
for i in str1:
    if i.islower():
        res += i.upper()
    elif i.isupper():
        res  += i.lower()
    else:
            res+=i
print(res)