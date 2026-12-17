# Pascal's Triangle (Dynamic programming, Easy)
# https://firecode.io/problems/py/pascals-triangle?ref=gh

from typing import List

class Solution:
    def generate(self, num_rows: int) -> List[List[int]]:
        triangle = []
        for i in range(num_rows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
            triangle.append(row)
            
        return triangle
