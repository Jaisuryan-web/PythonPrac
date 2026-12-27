a = list(map(int, input().split()))

a = sorted(set(a))

if len(a) < 2:
    print("Not enough distinct elements")
else:
    print("Second largest Element is:", a[-2])
    print("Second smallest Element is:", a[1])
    
'''a = list(map(int, input().split()))
k = int(input())

a = sorted(set(a))

if k <= 0 or len(a) < k:
    print("Not enough distinct elements")
else:
    print(f"{k}th smallest:", a[k - 1])
    print(f"{k}th largest:", a[-k])'''