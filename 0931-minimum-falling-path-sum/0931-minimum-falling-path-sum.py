class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        dp=[[0]*len(matrix) for _ in range(len(matrix))]
        dp[0]=matrix[0]
        k=len(matrix)
        for i in range(1,len(matrix)):
            for j in range(len(matrix)):
                if j==0:
                    dp[i][j]=min(matrix[i][j]+dp[i-1][j],matrix[i][j]+dp[i-1][j+1])
                elif j==k-1:
                    dp[i][j]=min(matrix[i][j]+dp[i-1][j],matrix[i][j]+dp[i-1][j-1])
                else:
                    dp[i][j]=min(matrix[i][j]+dp[i-1][j],matrix[i][j]+dp[i-1][j-1],matrix[i][j]+dp[i-1][j+1])
        return min(dp[-1])