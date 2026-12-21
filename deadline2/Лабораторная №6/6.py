def is_palindrome(phrase):
    s = "".join(phrase.lower().split())
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
        
    return True

print(is_palindrome("Топот"))
print(is_palindrome("Алгоритм"))
