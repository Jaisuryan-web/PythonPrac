a = list(map(int, input().split()))

seen = []
for i in a:
    if i in seen:
        print("Duplicate:", i)
        break
    seen.append(i)
else:
    print("No duplicates")