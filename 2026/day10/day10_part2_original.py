import sys
from collections import deque
from functools import reduce
from heapq import heappop, heappush


def solve(grid):
    grid = list(map(str.strip, grid.splitlines()))
    ROWS, COLS = len(grid), len(grid[0])
    assert all(len(row) == COLS for row in grid)

    starts = []
    ends = []
    for y in range(ROWS):
        for x in range(COLS):
            if grid[y][x] == "@":
                starts.append((x, y))
            if grid[y][x] == "S":
                ends.append((x, y))

    dist = {}

    def precompute(start):
        queue = deque()
        queue.append(start)
        dist[start] = 0
        while queue:
            x, y = queue.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < COLS):
                    continue
                if not (0 <= ny < ROWS):
                    continue
                if (nx, ny) in dist:
                    continue
                if grid[ny][nx] == "#":
                    continue
                dist[(nx, ny)] = dist[(x, y)] + 1
                queue.append((nx, ny))

    for end in ends:
        precompute(end)

    queue = []
    heappush(queue, (0, 0, (tuple(starts))))
    seen = set()
    while queue:
        _, d, xys = heappop(queue)
        if all(grid[y][x] == "S" for x, y in xys):
            # print(d)
            return d
        if xys in seen:
            continue
        seen.add(xys)
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nxys = []
            for x, y in xys:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < COLS):
                    nxys.append((x, y))
                    continue
                if not (0 <= ny < ROWS):
                    nxys.append((x, y))
                    continue
                if grid[ny][nx] == "#":
                    nxys.append((x, y))
                    continue
                nxys.append((nx, ny))
            nxys = tuple(nxys)
            heur = max(dist[(x, y)] for x, y in nxys)
            heappush(queue, (heur + d + 1, d + 1, nxys))
    assert False


grids = list(map(str.strip, sys.stdin.read().strip().split("\n\n")))
res = reduce(lambda a, b: a * b, (solve(g) for g in grids))
print(res)
