rows, cols = map(int, input().split())
mat = []

for _ in range(rows):
    row = list(map(int, input().split()))
    mat.append(row)


print("Matrix with Rows Reversed:")

for row in mat:
    print(*row[::-1])