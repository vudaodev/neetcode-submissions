class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def helper(r,c):
            '''Returns the area of the island that cell [r][c] is a part of, sinking it's cells to 0
               Returns 0 if cell at [r][c] is out of bounds, water or already sunk'''
            # BASE CASE: return 0 if out of bounds, or we land on a 0
            if r < 0 or c < 0 or r == rows or c == cols or grid[r][c] == 0:
                return 0 
    
            # Flood fill, then add 1 to recursive cases
            grid[r][c] = 0
            return 1 + helper(r-1,c) + helper(r+1,c) + helper(r,c-1) + helper(r,c+1)

        res = 0 
        rows, cols = len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    res = max(res,helper(r,c))
        return res

