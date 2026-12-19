#first repeating
str1 = input("Enter a String:")
seen = ""

for ch in str1:
    if ch in seen:
        print(ch)
        break
    seen += ch
else:
    print("No repeating character")
    
#All repeating
'''str1 = input()
seen = ""
repeating = []

for ch in str1:
    if ch in seen and ch not in repeating:
        repeating.append(ch)
    seen += ch

if repeating:
    print("Repeating characters:", repeating)
else:
    print("No repeating character")'''
