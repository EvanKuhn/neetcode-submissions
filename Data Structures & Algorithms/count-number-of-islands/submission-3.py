class Solution:

    def visit(self, grid: List[List[str]], visited: List[List[bool]], row: int, col: int) -> None:
        # Check for invalid coordinates
        if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
            return

        #print(f"- visiting ({row},{col}), value={grid[row][col]} visited={visited[row][col]}")

        # If the location is water ("0") or was visited, return
        if grid[row][col] == "0" or visited[row][col]:
            return

        # Mark that we visited this cell
        #print(f"- setting visited[{row}][{col}]=True")
        visited[row][col] = True
        #print(visited)
        
        # Visit adjacent cells
        self.visit(grid, visited, row+1, col)
        self.visit(grid, visited, row-1, col)
        self.visit(grid, visited, row, col+1)
        self.visit(grid, visited, row, col-1)


    def search(self, grid: List[List[str]], visited: List[List[bool]], row: int, col: int) -> int:
        # If the location is water ("0") or was visited, return
        if grid[row][col] == "0" or visited[row][col]:
            return 0

        # Visit this cell and surrounding cells
        self.visit(grid, visited, row, col)
        return 1


    def numIslands(self, grid: List[List[str]]) -> int:
        nrows = len(grid)
        ncols = len(grid[0])

        # Maintain a grid of flags indicating if the location was visited
        #visited = [[False] * ncols] * nrows  # DOESN"T WORK! Copies the first list!
        visited = [[False] * ncols for _ in range(nrows)] 
        count = 0
        #print(visited)

        for row in range(nrows):
            for col in range(ncols):
                #print(f"examining ({row},{col})")
                count += self.search(grid, visited, row, col)

        return count