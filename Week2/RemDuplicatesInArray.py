a = list(map(int, input().split()))

seen = set()
result = []

for x in a:
    if x not in seen:
        result.append(x)
        seen.add(x)

print(result)