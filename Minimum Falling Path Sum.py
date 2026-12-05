#Problem 2
#Using Dynamic programming.
#T: O(n^2)
#S: O(n^2)



class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        cache = {}
        n = len(matrix)

        def dfs(r, c):
            if r == n:
                return 0

            if c >= n or c < 0:
                return float('inf')

            if (r, c) in cache:
                return cache[(r, c)]

            cache[(r,c)] = matrix[r][c] + min(dfs(r+1, c), dfs(r+1, c+1), dfs(r+1, c-1))

            return cache[(r,c)]

        res = float('inf')
        for c in range(0, n):
            res = min(res, dfs(0, c))

        return res