def is_palindrome(S):
    if len(S) <= 1:
        return True
    else:
        if S[0] != S[-1]:
            return False
        else:
            return is_palindrome(S[1:-1])
S = input()
if is_palindrome(S):
    print("Palindrome")
else:
    print("Not Palindrome")
