a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = sorted(a + b)

n = len(c)
mid = n // 2

if n % 2 == 0:
    print((c[mid-1] + c[mid]) / 2)
else:
    print(c[mid])