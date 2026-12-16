# Excel Sheet Column Number (Math, Easy)
# https://firecode.io/problems/py/excel-sheet-column-number?ref=gh

import string

class Solution:
    def title_to_number(self, column_title: str) -> int:
        CHAR_MAP = { ch: ord(ch) - ord("A") + 1 for ch in string.ascii_uppercase}

        output = 0
        exp = 0
        for i in range(len(column_title) - 1, -1, -1):
            char = column_title[i]
            output += (26 ** exp) * CHAR_MAP[char]
            exp += 1

        return output
