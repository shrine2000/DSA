class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return [[]]

        M, N = len(heights), len(heights[0])

        def bfs(start):
            visited = set(start)
            queue = deque(visited)
            while queue:
                current = queue.popleft()
                for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    nr, nc = dr + current[0], dc + current[1]
                    if (
                        0 <= nr < M
                        and 0 <= nc < N
                        and (nr, nc) not in visited
                        and heights[current[0]][current[1]] <= heights[nr][nc]
                    ):
                        queue.append((nr, nc))
                        visited.add((nr, nc))
            return visited

        pacific = [(0, j) for j in range(N)] + [(i, 0) for i in range(M)]
        atlantic = [(M - 1, j) for j in range(N)] + [(i, N - 1) for i in range(M)]
        pacific = bfs(pacific)
        atlantic = bfs(atlantic)

        return [list(cell) for cell in pacific & atlantic]
