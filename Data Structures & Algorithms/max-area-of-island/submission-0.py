class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        result = 0

        def dfs(size, r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] == 0:
                return size

            size += 1
            grid[r][c] = 0
            
            dir = [[0, 1], [1, 0], [0, -1], [-1, 0]]
            for d in dir:
                size = dfs(size, r + d[0], c + d[1])

            return size

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    size = dfs(0, r, c)
                    result = max(result, size)
        
        return result