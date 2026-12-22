# Climbing Stairs (Dynamic programming, Easy)
# https://firecode.io/problems/py/climbing-stairs?ref=gh

from collections import defaultdict

class Solution:
    def climb_stairs(self, n: int) -> int:
        memo = defaultdict(int)
        return self._climb_stairs(n, memo)

    def _climb_stairs(self, n: int, memo: dict) -> int:
        if 0 <= n <= 2:
            return n

        if n in memo:
            return memo[n]

        one_step = self._climb_stairs(n - 1, memo) 
        two_step = self._climb_stairs(n - 2, memo)

        memo[n] = one_step + two_step

        return memo[n]
