# Power of Two (Recursion, Easy)
# https://firecode.io/problems/py/power-of-two?ref=gh

class Solution:
    def is_power_of_two(self, n: int) -> bool:
        if n < 1:
            return False
        
        if n <= 2:
            return True 

        if n % 2 != 0:
            return False

        return self.is_power_of_two(n / 2)
