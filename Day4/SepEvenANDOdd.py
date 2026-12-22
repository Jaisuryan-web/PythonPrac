arr1 = list(map(int, input("Enter the elements;").split()))
evn_arr = []
odd_arr = []
for i in arr1:
    if i % 2 == 0:
        evn_arr.append(i)
    else:
        odd_arr.append(i)
print("EVEN ELEMENTS:",evn_arr);print("ODD ELEMENTS:",odd_arr)