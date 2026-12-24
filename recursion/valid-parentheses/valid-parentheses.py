# Valid Parentheses (Recursion, Easy)
# https://firecode.io/problems/py/valid-parentheses?ref=gh

PARENS_MAP = {
    '}': '{',
    ']': '[',
    ')': '(', 
}

class Solution:
    def check_valid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        stack = []
        
        for paren in s:
            # check if open parens -> add to stack
            if paren in PARENS_MAP.values():
                stack.append(paren)
            # otherwise, it's a closed paren
            elif not stack or PARENS_MAP[paren] != stack.pop():
                return False

        return True
