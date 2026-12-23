rows, cols = map(int, input().split())
mat = []
for _ in range(rows):
    row = list(map(int, input().split()))
    mat.append(row)

largest = None
second = None
for row in mat:
    for val in row:
        if largest is None or val > largest:
            second = largest
            largest = val
        elif val != largest and (second is None or val > second):
            second = val
print(second)