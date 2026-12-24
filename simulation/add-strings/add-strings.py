# Add Strings (Simulation, Easy)
# https://firecode.io/problems/py/add-strings?ref=gh

class Solution:
    def add_strings(self, num1: str, num2: str) -> str:
        list1, list2 = list(num1), list(num2)
        digits = []
        carry = 0

        while list1 or list2 or carry:
            digit1 = int(list1.pop()) if list1 else 0
            digit2 = int(list2.pop()) if list2 else 0
            subtotal = digit1 + digit2 + carry
            digit = subtotal % 10
            carry = subtotal // 10
            digits.append(str(digit))

        return "".join(reversed(digits))
