A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
B = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

r1, c1 = len(A), len(A[0])
r2, c2 = len(B), len(B[0])

if c1 != r2:
    print("Multiplication not possible")
else:
    result = [
        [sum(A[i][k] * B[k][j] for k in range(c1)) for j in range(c2)]
        for i in range(r1)
    ]
    for row in result:
        print(row)