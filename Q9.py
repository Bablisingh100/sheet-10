def power(x, n):
    if n == 0:
        return 1
    else:
        return x * power(x, n - 1)
x, n = map(int, input().split())
result = power(x, n)
print(result)

