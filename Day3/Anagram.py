s1 = input("Enter a String:")
s2 = input("Enter another String:")

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")