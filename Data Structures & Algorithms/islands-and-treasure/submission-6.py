
WATER = -1
TREASURE = 0

class Solution:
    def search(self, grid: List[List[int]], x: int, y: int) -> None:
        assert grid[x][y] == TREASURE
        queue = deque()

        # Enqueue neighbors
        queue.append((x+1, y, 1))
        queue.append((x-1, y, 1))
        queue.append((x, y+1, 1))
        queue.append((x, y-1, 1))


        while queue:
            x, y, dist = queue.popleft()

            # Skip invalid coords
            if x < 0 or y < 0 or x >= len(grid) or y >= len(grid[0]):
                continue

            value = grid[x][y]

            # Skip water or treasure
            if value == WATER or value == TREASURE:
                continue

            # If we found a faster path, save the distance and visit neighbors
            if dist < value:
                grid[x][y] = dist
                queue.append((x+1, y, dist+1))
                queue.append((x-1, y, dist+1))
                queue.append((x, y+1, dist+1))
                queue.append((x, y-1, dist+1))




    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        treasures: list[tuple] = []
        nrows = len(grid)
        ncols = len(grid[0])

        # Find location of treasures
        for x in range(nrows):
            for y in range(ncols):
                if grid[x][y] == TREASURE:
                    treasures.append((x,y))

        # Run BFS from each treasure loc
        for x, y in treasures:
            self.search(grid, x, y)
