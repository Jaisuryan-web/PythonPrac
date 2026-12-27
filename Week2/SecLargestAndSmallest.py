a = list(map(int, input().split()))

a = sorted(set(a))

if len(a) < 2:
    print("Not enough distinct elements")
else:
    print("Second largest Element is:", a[-2])
    print("Second smallest Element is:", a[1])