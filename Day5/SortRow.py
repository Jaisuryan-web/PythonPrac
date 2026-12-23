rows, col = map(int, input().split())

mat = []
for _ in range(rows):
    mat.append(list(map(int, input().split())))

print("Sorted Rows:")
for row in mat:
    row.sort()
    print(*row)