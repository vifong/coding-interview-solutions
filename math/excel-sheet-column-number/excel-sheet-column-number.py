# Excel Sheet Column Number (Math, Easy)
# https://firecode.io/problems/py/excel-sheet-column-number?ref=gh

class Solution:
    def title_to_number(self, column_title: str) -> int:

        def get_char_value(c):
            return ord(c) - ord("A") + 1

        exponent = 0
        result = 0

        # iterate in reverse
        for i in range(len(column_title) - 1, -1, -1):
            char_value = get_char_value(column_title[i])
            result += char_value * (26 ** exponent)
            exponent += 1

        return result
