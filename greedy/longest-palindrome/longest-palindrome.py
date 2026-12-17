# Longest Palindrome (Greedy, Easy)
# https://firecode.io/problems/py/longest-palindrome?ref=gh

from collections import Counter

class Solution:
    def longest_palindrome(self, s: str) -> int:
        # Keep a Counter of char -> frequency
        # Even counts -> char can be on both sides
        # Odds counts that are >1 can be split into evens with 1 remainder
        # Remainder counts -> can only have one remainder char, for the middle slot 
        # We only need the length
        # longest_palindrome = num_evens + (1 if there's an odd, or 0 of no odds)

        counts = Counter(s)
        pairs = 0
        middle = False

        for char, count in counts.items():
            # even
            if count % 2 == 0:
                pairs += count
            # odd
            else:
                pairs += count - 1 
                middle = True
        
        return pairs + (1 if middle else 0)
