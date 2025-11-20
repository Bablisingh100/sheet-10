def sum_of_digits(N):
    if N == 0:
        return 0
    else:
        return (N % 10) + sum_of_digits(N // 10)
N = int(input())
result = sum_of_digits(N)
print(result)
