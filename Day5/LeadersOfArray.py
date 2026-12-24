n = int(input())
arr = list(map(int, input().split()))

leaders = []
if n > 0:
    max_right = arr[n - 1]
    leaders.append(max_right)
    for i in range(n - 2, -1, -1):
        if arr[i] >= max_right:
            max_right = arr[i]
            leaders.append(arr[i])
    leaders.reverse()
print(*leaders)