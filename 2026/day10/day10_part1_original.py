import sys
from collections import deque
from functools import reduce


def solve(grid):
    grid = list(map(str.strip, grid.splitlines()))
    ROWS, COLS = len(grid), len(grid[0])
    assert all(len(row) == COLS for row in grid)

    starts = []
    for y in range(ROWS):
        for x in range(COLS):
            if grid[y][x] == "@":
                starts.append((x, y))

    def bfs(sx, sy):
        queue = deque()
        queue.append((sx, sy, 0))
        seen = set()
        while queue:
            x, y, d = queue.popleft()
            if (x, y) in seen:
                continue
            seen.add((x, y))
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < COLS):
                    continue
                if not (0 <= ny < ROWS):
                    continue
                if (nx, ny) in seen:
                    continue
                if grid[ny][nx] == "#":
                    continue
                if grid[ny][nx] == "S":
                    return d + 1
                queue.append((nx, ny, d + 1))
        assert False

    return reduce(lambda a, b: a + b, (bfs(*s) for s in starts))


grids = list(map(str.strip, sys.stdin.read().strip().split("\n\n")))
res = reduce(lambda a, b: a * b, (solve(g) for g in grids))
print(res)
