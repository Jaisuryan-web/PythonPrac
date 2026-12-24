a = list(map(int, input().split()))
seen = set()
dups = set()
for i in a:
    if i in seen:
        dups.add(i)
    else:
        seen.add(i)

if dups:
    print("Duplicates:", *sorted(dups))
else:
    print("No duplicates")