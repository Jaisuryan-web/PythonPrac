arr = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter k: "))
n = len(arr)

if n > 0:
    k %= n

    # Left rotation in-place
    left_arr = arr[:]
    for l, r in [(0, k - 1), (k, n - 1), (0, n - 1)]:
        while l < r:
            left_arr[l], left_arr[r] = left_arr[r], left_arr[l]
            l += 1
            r -= 1
    print("Left rotation:", *left_arr)
    # Right rotation in-place
    '''right_arr = arr[:]
    for l, r in [(0, n - 1), (0, k - 1), (k, n - 1)]:
        while l < r:
            right_arr[l], right_arr[r] = right_arr[r], right_arr[l]
            l += 1
            r -= 1

    
    print("Right rotation:", *right_arr)'''