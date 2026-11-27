class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        rows, cols = len(image), len(image[0])
        start_color = image[sr][sc]

        if start_color == color:
            return image

        def dfs(r,c):
            # return condition (out of bounds, different colour)
            if r < 0 or c < 0 or r == rows or c == cols or image[r][c] != start_color:
                return 
            # change condition
            image[r][c] = color
            # recursive case
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)

        dfs(sr,sc)
        return image