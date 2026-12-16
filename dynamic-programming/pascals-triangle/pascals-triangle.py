# Pascal's Triangle (Dynamic programming, Easy)
# https://firecode.io/problems/py/pascals-triangle?ref=gh

from typing import List

class Solution:
    def generate(self, num_rows: int) -> List[List[int]]:
        # The size of the bottom row is equal to `num_rows`
        # The first and last value in a row is always 1
        # Otherwise, p[i][j] = p[i-1][j] + p[i-1][j-1]

        pt = []
        
        for i in range(num_rows):
            if i == 0:
                pt.append([1])
            elif i == 1:
                pt.append([1, 1])
            else:
                row = [1]
                for j in range(1, i):
                    row.append(pt[i - 1][j] + pt[i - 1][j - 1])
                row.append(1)
                pt.append(row)

        return pt
