# Longest Palindrome (Greedy, Easy)
# https://firecode.io/problems/py/longest-palindrome?ref=gh

from collections import Counter

class Solution:
    def longest_palindrome(self, s: str) -> int:
        pairs = 0
        has_odd = False

        counts = Counter(s)

        for char, count in counts.items():
            pairs += int(count / 2)
            if count % 2 == 1:
                has_odd = True
            
        return (pairs * 2) + (1 if has_odd else 0)
