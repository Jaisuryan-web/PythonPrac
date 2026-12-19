list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
s_list1 = sorted(list1)
s_list2 = sorted(list2)
Result = s_list1+s_list2
print(Result)

fin =set(Result)
print(*fin)