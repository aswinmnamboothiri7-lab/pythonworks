def is_palindrome(word):
    reversed_text=word[::-1]
    return word==reversed_text
print(is_palindrome("madam"))
print(is_palindrome("malayalam"))
print(is_palindrome("dam"))