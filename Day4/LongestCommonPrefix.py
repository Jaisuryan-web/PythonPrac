strs = list(map(str, input("Enter a List of Strings:")))
for i in range(len(strs[0])):
            for s in strs[1:]:
                if len(s) <= i or s[i] != strs[0][i]:
                    print( s[:i])
print(strs[0])