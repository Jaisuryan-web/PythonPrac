a = list(map(int, input().split()))
target = int(input("Enter a Target Number:"))

count = 0

for i in a:
    if i == target:
        count += 1

print("Frequency:", count)

'''Built In
a= list(map(int,input().split()))
target = int(input())
print("Freq  :",a.count(target))'''
