from typing import List
from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        def bfs(queue, visited):
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            while queue:
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        (nr, nc) not in visited and
                        heights[nr][nc] >= heights[r][c]):

                        visited.add((nr, nc))
                        queue.append((nr, nc))

        for r in range(rows):
            pacific.add((r, 0))
            atlantic.add((r, cols - 1))

        for c in range(cols):
            pacific.add((0, c))
            atlantic.add((rows - 1, c))

        bfs(deque(pacific), pacific)
        bfs(deque(atlantic), atlantic)

        result = []

        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific and (r, c) in atlantic:
                    result.append([r, c])

        return result