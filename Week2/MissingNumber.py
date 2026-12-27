a = list(map(int, input().split()))
n = len(a) + 1
expected = n * (n + 1) // 2
actual = sum(a)

print("The Missing Number is:",expected - actual)