s = input("Enter a string: ")
freq = {}
for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print("Frequency is:", freq, "and the first non-repeating character is:", end=" ")

for i, ch in enumerate(s):
    if freq[ch] == 1:
        print(ch)  
        break
else:
    print(-1)