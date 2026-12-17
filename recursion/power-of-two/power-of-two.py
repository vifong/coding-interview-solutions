# Power of Two (Recursion, Easy)
# https://firecode.io/problems/py/power-of-two?ref=gh

class Solution:
    def is_power_of_two(self, n: int) -> bool:
        if n <= 0:
            return False
        
        minus_one = n - 1
        cleared = n & minus_one
        return cleared == 0
