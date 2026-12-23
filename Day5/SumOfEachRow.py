rows, cols = map(int, input().split())
mat = []
for i in range(rows):
    row = list(map(int, input().split()))
    mat.append(row)

for row in mat:
    total = 0
    for val in row:
        total += val
    print(total)