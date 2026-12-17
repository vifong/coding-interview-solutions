# Longest Palindrome (Greedy, Easy)
# https://firecode.io/problems/py/longest-palindrome?ref=gh

from collections import Counter

class Solution:
    def longest_palindrome(self, s: str) -> int:
        # Keep a Counter of char -> frequency
        # Even counts -> char can be on both sides
        # Odds counts that are >1 can be split into evens with 1 remainder
        # There can be only 1 remainder for the middle slot
        # We only need the length
        # longest_palindrome = num_evens + (1 if there's an odd, or 0 of no odds)

        counts = Counter(s)
        evens = 0
        has_odd = False

        for char, count in counts.items():
            # even
            if count % 2 == 0:
                evens += count
            # odd
            else:
                evens += count - 1 
                has_odd = True
        
        return evens + (1 if has_odd else 0)
