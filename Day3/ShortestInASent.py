str1  = input("enter a sentence:")
words = str1.split()

shortest = words[0]

for word in words:
    if len(word) < len(shortest):
        shortest = word

print(shortest)