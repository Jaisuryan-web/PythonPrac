rows, cols = map(int, input().split())
mat = []

for i in range(rows):
    row = list(map(int, input().split()))
    mat.append(row)

symmetric = rows == cols and all(
    mat[i][j] == mat[j][i]
    for i in range(rows)
    for j in range(i + 1, cols)
)
print(symmetric)