class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        qu = collections.deque()
        fresh = 0
        minutes = 0
        dir = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    qu.append((r, c))

        
        while qu and fresh > 0:
            length = len(qu)
            for i in range(length):
                r, c = qu.popleft()

                for p, q in dir:
                    row, col = r + p, c + q
                    if row >=0 and row < len(grid) and col >= 0 and col < len(grid[0]) and grid[row][col] == 1:
                        grid[row][col] = 2
                        qu.append((row, col))
                        fresh -= 1
            
            minutes += 1
        
        if fresh == 0:
            return minutes
        
        return -1