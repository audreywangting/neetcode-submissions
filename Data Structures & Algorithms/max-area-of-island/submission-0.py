class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # keep updating the max_area of island
        # use dfs to explore the area of island
        visited = set()
        n = len(grid) # row
        m = len(grid[0]) # col
        max_area = 0        

        def dfs(r, c):
            if r >= n or r < 0 or c >= m or c < 0:
                return 0

            if (r, c) in visited or grid[r][c] == 0:
                return 0

            visited.add((r, c))


            return (1 + dfs(r-1, c) + dfs(r+1, c) + dfs(r, c+1) + dfs(r, c-1))

        for row in range(n):
            for col in range(m):
                if grid[row][col] == 1 and (row, col) not in visited:
                    area = dfs(row, col)

                    max_area = max(max_area, area)

        return max_area

            
