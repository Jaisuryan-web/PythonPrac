a = list(map(int, input().split()))

total = sum(a)
left = 0

for i in range(len(a)):
    total -= a[i]

    if left == total:
        print("Equilibrium Index:", i)
        break

    left += a[i]

else:
    print("No equilibrium index")