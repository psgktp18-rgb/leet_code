from collections import deque

class Solution:
    def numIslands(self, grid):
        m = len(grid)
        n = len(grid[0])

        visited = set()

        def bfs(i, j):
            queue = deque()
            queue.append((i, j))

            while queue:
                r, c = queue.popleft()

                if r < 0 or r >= m or c < 0 or c >= n:
                    continue

                if grid[r][c] == "0":
                    continue

                if (r, c) in visited:
                    continue

                visited.add((r, c))

                queue.append((r + 1, c))
                queue.append((r - 1, c))
                queue.append((r, c + 1))
                queue.append((r, c - 1))

        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in visited:
                    bfs(i, j)
                    count += 1

        return count