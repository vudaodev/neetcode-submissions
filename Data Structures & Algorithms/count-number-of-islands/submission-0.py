class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        def floodfill(r,c):
            # base: if out of bounds or 0 or already seen, return
            if r < 0 or c < 0 or r == rows or c == cols or grid[r][c] == "0" or (r,c) in seen:
                return
            # base: if '1' and not added yet, add to seen
            seen.add((r,c))
            # recursive: all 4 directions
            floodfill(r,c-1)
            floodfill(r,c+1)
            floodfill(r-1,c)
            floodfill(r+1,c)

        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in seen:
                    count += 1
                    # seen.add((r,c)) <--- why does this mess things up => returns on the first line of flood fill helper everytime, making it useless
                    floodfill(r,c)
        
        return count   