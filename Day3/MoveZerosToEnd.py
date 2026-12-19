list1 = list(map(int, input().split()))
ch_list1 = []
for i in list1:
    if i != 0:
        ch_list1.append(i)
        
for i in list1:
    if i == 0:
        ch_list1.append(i)

print(ch_list1)