# Add Strings (Simulation, Easy)
# https://firecode.io/problems/py/add-strings?ref=gh

BASE_TEN = 10

class Solution:
    def add_strings(self, num1: str, num2: str) -> str:
        exponent = 0
        i1, i2 = len(num1) - 1, len(num2) - 1

        result = ""
        carry = 0
        while i1 >= 0 or i2 >= 0:
            digit1 = int(num1[i1]) if i1 >= 0 else 0
            digit2 = int(num2[i2]) if i2 >= 0 else 0

            subtotal = digit1 + digit2 + carry
            result += str(subtotal % 10)
            carry = subtotal // 10
            i1 -= 1
            i2 -= 1

        result = result[::-1]
        if carry > 0:
            result = str(carry ) + result
        return result
