# Letter Combinations of a Phone Number (Backtracking, Easy)
# https://firecode.io/problems/py/letter-combinations-of-a-phone-number?ref=gh

from typing import List

DIGIT_TO_LETTER = {
    '1': [],
    '2': ['a', 'b', 'c'],
    '3': ['d', 'e', 'f'],
    '4': ['g', 'h', 'i'],
    '5': ['j', 'k', 'l'],
    '6': ['m', 'n', 'o'],
    '7': ['p', 'q', 'r', 's'],
    '8': ['t', 'u', 'v'],
    '9': ['w', 'x', 'y', 'z'],
    '0': ['+'],
}

class Solution:

    def letter_combinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        return self._letter_combinations(digits, 0)

    def _letter_combinations(self, digits: str, index: int) -> List[str]:
        if index >= len(digits):
            return [""]

        letters = DIGIT_TO_LETTER[digits[index]]
        downstream_combos = self._letter_combinations(digits, index + 1)

        combos = []
        for letter in letters:
            for combo in downstream_combos:
                combos.append(letter + combo)

        return combos
