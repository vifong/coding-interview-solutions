# First Bad Version (Binary search, Easy)
# https://firecode.io/problems/py/first-bad-version?ref=gh

import math

def _make_api():
    bad = 0
    calls = 0
    limit = 0

    def start(n, first_bad):
        nonlocal bad, calls, limit
        bad = first_bad
        calls = 0
        limit = 2
        power = 1
        while power < n:
            power *= 2
            limit += 1

    def is_bad(version):
        nonlocal calls
        if calls <= limit:
            calls += 1
        if calls > limit:
            return True
        return version >= bad

    def too_many_calls():
        return calls > limit

    return start, is_bad, too_many_calls

_start, _is_bad, _too_many_calls = _make_api()

class Solution:
    def first_bad_version(self, n: int) -> int:
        return self._binary_search(0, n)

    def _binary_search(self, lo: int, hi: int) -> int:
        mid = math.floor((lo + hi) / 2)
        is_bad = self.is_bad_version(mid)
        # if already bad, search left
        if is_bad:
            # if there is no more left, then we found the first bad version
            if lo == mid:    
                return mid
            else:
                return self._binary_search(lo, mid)
        # if not yet bad, search right
        else:
            return self._binary_search(mid + 1, hi)

    def is_bad_version(self, version: int) -> bool:
        return _is_bad(version)

    def check_first_bad_version(self, n: int, bad: int) -> str:
        _start(n, bad)
        answer = self.first_bad_version(n)
        if _too_many_calls():
            return "too many API calls"
        return str(answer)
