def reverse_string(S):
    if len(S) == 0:
        return S
    else:
        return S[-1] + reverse_string(S[:-1])
S = input()
reversed_S = reverse_string(S)
print(reversed_S)
