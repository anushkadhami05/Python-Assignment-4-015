def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]


print("madam", is_palindrome("madam"))
print("python", is_palindrome("python"))
