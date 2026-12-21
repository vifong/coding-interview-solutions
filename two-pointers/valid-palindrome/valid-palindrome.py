# Valid Palindrome (Two pointers, Easy)
# https://firecode.io/problems/py/valid-palindrome?ref=gh

class Solution:
    def is_palindrome(self, s: str) -> bool:
        start = 0
        end = len(s) - 1

        while start < end:
            while not s[start].isalnum() and start < end:
                start += 1

            while not s[end].isalnum() and start < end:
                end -= 1

            if not s[start].lower() == s[end].lower():
                return False
            
            start += 1
            end -= 1

        return True
