# Time Complexity : O(n^2), where n is the number of rows/cols
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We update the given matrix in-place by checking the accessible cells one row up.
#          2. By the end, last row will have all the min path values and we return the min from the last row.
#          3. If in-place is not allowed then the space becomes O(n), as we would need a 1D array to store the previous row.

class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        for i in range(1, ROWS):
            for j in range(COLS):
                matrix[i][j] += min(matrix[i - 1][max(j - 1 , 0)], matrix[i - 1][min(j + 1 , COLS - 1)], matrix[i - 1][j])
        return min(matrix[-1])
