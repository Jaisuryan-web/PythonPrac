st = input("Enter a Word:")
result =""

for i in st:
    if i not in result:
        print(i,"=", st.count(i))
        result+=i
print(result)

'''word = "Banana"
for i in range(len(word)):
    count = 0
    for j in range(len(word)):
        if word[i] == word[j]:
            count+=1
print(word[i],":",count)'''
