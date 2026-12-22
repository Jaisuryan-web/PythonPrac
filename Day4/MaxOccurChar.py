str1 = input("Enter a String:")
result = ""
max_cnt = 0
for i in str1:
    cnt = str1.count(i)
    
    if cnt>max_cnt:
        max_cnt = cnt
        result = i
print("MAXIMUM CHAR:",result)
print("MAXIMUM FREQUENCY:",cnt)        