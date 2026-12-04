class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        dp = matrix[0][:]

        for i in range(1, n):
            temp = [0] * n

            for j in range(n):
                temp[j] = matrix[i][j] + min(dp[max(0, j-1):j+2])

            dp = temp

        return min(dp)