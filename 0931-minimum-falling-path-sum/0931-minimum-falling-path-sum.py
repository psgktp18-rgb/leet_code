class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        dp = [[0] * n for _ in range(n)]

        dp[0] = matrix[0][:]

        for i in range(1, n):
            for j in range(n):
                up = dp[i-1][j]

                left = dp[i-1][max(0, j-1)]

                right = dp[i-1][min(n-1, j+1)]

                dp[i][j] = matrix[i][j] + min(up, left, right)

        return min(dp[-1])