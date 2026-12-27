a = list(map(int, input().split()))

minimum = a[0]
max_diff = 0
for x in a:
    diff = x - minimum
    max_diff = max(max_diff, diff)
    minimum = min(minimum, x)
print(max_diff)
