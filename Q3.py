def print_numbers(N):
    if N == 1:
        print(1, end=' ')
    else:
        print_numbers(N - 1)
        print(N, end=' ')
N = int(input())
print_numbers(N)
