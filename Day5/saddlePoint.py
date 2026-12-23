rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter matrix rows (space-separated):")
matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

row_mins = [min(row) for row in matrix]
col_maxs = [max(col) for col in zip(*matrix)]

saddle_points = [
    matrix[r][c]
    for r in range(rows)
    for c in range(cols)
    if matrix[r][c] == row_mins[r] == col_maxs[c]
]

if saddle_points:
    print("Saddle point(s):", *saddle_points)
else:
    print("No saddle point")
