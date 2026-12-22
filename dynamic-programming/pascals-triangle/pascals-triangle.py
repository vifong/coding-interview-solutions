# Pascal's Triangle (Dynamic programming, Easy)
# https://firecode.io/problems/py/pascals-triangle?ref=gh

from typing import List

class Solution:
    def generate(self, num_rows: int) -> List[List[int]]:
        triangle = []

        for i in range(num_rows):
            # if i == 0:
            #     triangle.append([1])
            # elif i == 1:
            #     triangle.append([1, 1])
            # else:
            row = [1]
            for j in range(1, i):
                row.append(triangle[i - 1][j - 1] + triangle[i - 1][j])
            if i > 0:
                row.append(1)
            triangle.append(row)

        return triangle
