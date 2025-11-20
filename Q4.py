def print_numbers_reverse(N):
    if N == 1:
        print(1, end=' ')
    else:
        print(N, end=' ')
        print_numbers_reverse(N - 1)
N = int(input())
print_numbers_reverse(N)

