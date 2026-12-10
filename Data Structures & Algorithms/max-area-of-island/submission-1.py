class Solution:



    def visit(self, grid: List[List[str]], visited: List[List[bool]], row: int, col: int) -> None:
        # Check for invalid coordinates
        if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
            return 0

        # If the location is water ("0") or was visited, return
        if grid[row][col] == 0 or visited[row][col]:
            return 0

        # Mark that we visited this cell
        visited[row][col] = True
        size = 1  # Count current cell
        
        # Visit adjacent cells
        size += self.visit(grid, visited, row+1, col)
        size += self.visit(grid, visited, row-1, col)
        size += self.visit(grid, visited, row, col+1)
        size += self.visit(grid, visited, row, col-1)
        return size


    # def search(self, grid: List[List[str]], visited: List[List[bool]], row: int, col: int) -> int:
    #     # If the location is water ("0") or was visited, return
    #     if grid[row][col] == "0" or visited[row][col]:
    #         return 0

    #     # Visit this cell and surrounding cells
    #     return self.visit(grid, visited, row, col)



    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        nrows = len(grid)
        ncols = len(grid[0])

        # Maintain a grid of flags indicating if the location was visited
        visited = [[False] * ncols for _ in range(nrows)] 
        max_size = 0

        for row in range(nrows):
            for col in range(ncols):
                island_size = self.visit(grid, visited, row, col)
                max_size = max(max_size, island_size)

        return max_size

