class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def helper(r,c):
            count = 0
            # return 0 if out of bounds, or we land on a 0
            if r < 0 or c < 0 or r == rows or c == cols or grid[r][c] == 0:
                return count 
            # Flood fill and increment count by 1
            grid[r][c] = 0
            count += 1
            # recursive cases
            count += helper(r-1,c) 
            count += helper(r+1,c)
            count += helper(r,c-1)
            count += helper(r,c+1)
            # return count
            return count
    

        res = 0 
        rows, cols = len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    res = max(res,helper(r,c))
        
        return res