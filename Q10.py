def count_digits(N):
    if N == 0:
        return 0
    else:
        return 1 + count_digits(N // 10)
N = int(input())
result = count_digits(N)
print(result)
