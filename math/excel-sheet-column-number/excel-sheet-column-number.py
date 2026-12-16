# Excel Sheet Column Number (Math, Easy)
# https://firecode.io/problems/py/excel-sheet-column-number?ref=gh

import string

class Solution:
    def title_to_number(self, column_title: str) -> int:
        CHAR_MAP = { ch: ord(ch) - ord("A") + 1 for ch in list(string.ascii_uppercase)}

        output = 0
        k = len(column_title)
        for base in range(k):
            ndx = k - base - 1
            char = column_title[ndx]
            output += (26 ** base) * CHAR_MAP[char]

        return output
