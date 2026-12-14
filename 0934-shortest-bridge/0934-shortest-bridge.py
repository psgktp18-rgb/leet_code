from collections import deque

class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:

        n = len(grid)
        visited = set()
        queue = deque()
        island = deque()

        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        # Find the first island's starting cell
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    queue.append((i,j))
                    visited.add((i,j))
                    break
            if queue:
                break

        # BFS 1: Collect the entire first island
        while queue:
            r,c = queue.popleft()
            island.append((r,c,0))

            for dr,dc in directions:
                nr,nc = r+dr,c+dc

                if 0 <= nr < n and 0 <= nc < n:
                    if grid[nr][nc] == 1 and (nr,nc) not in visited:
                        visited.add((nr,nc))
                        queue.append((nr,nc))

        # BFS 2: Find the shortest bridge
        while island:
            r,c,dist = island.popleft()

            for dr,dc in directions:
                nr,nc = r+dr,c+dc

                if 0 <= nr < n and 0 <= nc < n:
                    if (nr,nc) not in visited:

                        if grid[nr][nc] == 1:
                            return dist

                        visited.add((nr,nc))
                        island.append((nr,nc,dist+1))