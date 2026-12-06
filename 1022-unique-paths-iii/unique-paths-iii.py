class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        R, C = len(grid), len(grid[0])
        visited = set()
        count = 0
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        total = 0

        for i in range(R):
            for j in range(C):
                if grid[i][j] != -1:
                    total += 1


        def dfs(x, y, steps):
            nonlocal count
            if 0 <= x < R and 0 <= y < C:
                if grid[x][y] == -1:
                    return

                if (x, y) in visited:
                    return

                if grid[x][y] == 2:
                    if steps == total:
                        count += 1
                    return

                visited.add((x, y))
                for nx, ny in directions:
                    dfs(nx + x, ny + y, steps + 1)
                visited.remove((x, y))


        for i in range(R):
            for j in range(C):
                if grid[i][j] == 1:
                    dfs(i, j, 1)
        return count
