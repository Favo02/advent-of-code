import sys
from collections import deque
from functools import reduce

grid = list(map(list, map(str.strip, sys.stdin.read().strip().splitlines())))
ROWS, COLS = len(grid), len(grid[0])

PIECES = {
    ("-", +1, 0): {"-", "J", "7"},
    ("-", -1, 0): {"-", "L", "F"},
    ("|", 0, -1): {"|", "F", "7"},
    ("|", 0, +1): {"|", "L", "J"},
    ("F", 0, +1): {"|", "L", "J"},
    ("F", +1, 0): {"-", "J", "7"},
    ("J", -1, 0): {"-", "F", "L"},
    ("J", 0, -1): {"|", "F", "7"},
    ("7", 0, +1): {"|", "J", "L"},
    ("7", -1, 0): {"-", "F", "L"},
    ("L", +1, 0): {"-", "7", "J"},
    ("L", 0, -1): {"|", "7", "F"},
}

DIRS = {
    (+1, 0): {"-", "F", "L"},
    (-1, 0): {"-", "7", "J"},
    (0, +1): {"|", "F", "7"},
    (0, -1): {"|", "L", "J"},
}

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def deduce(x, y):
    # print(x, y)
    available = {"-", "|", "F", "L", "7", "J"}
    reachable = set()
    for dx, dy in DIRS:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < COLS):
            continue
        if not (0 <= ny < ROWS):
            continue
        if grid[ny][nx] == "#":
            continue
        if grid[ny][nx] == "." or grid[ny][nx] in DIRS[(-dx, -dy)]:
            reachable.add(((nx, ny), (dx, dy)))
        if (grid[ny][nx], -dx, -dy) in PIECES:
            available &= PIECES[(grid[ny][nx], -dx, -dy)]
        # if grid[ny][nx] == ".":
        #     continue
        # assert grid[ny][nx] in valid
    # print("  aval", available)
    if len(available) == 1:
        return True, available.pop()
    # print("  reach", reachable)
    if len(reachable) == 2:
        poss = reduce(lambda a, b: DIRS[a[1]] & DIRS[b[1]], reachable)
        return True, poss.pop()
    return False, None


def pprint():
    for line in grid:
        print("".join(line))
    print()


queue = deque()
for y in range(ROWS):
    for x in range(COLS):
        if grid[y][x] == ".":
            queue.append((x, y))

while queue:
    x, y = queue.popleft()
    # print(x, y)
    v, poss = deduce(x, y)
    if not v:
        continue
    grid[y][x] = poss
    # print(x, y, poss)
    # pprint()
    for dx, dy in DIRS:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < COLS):
            continue
        if not (0 <= ny < ROWS):
            continue
        if grid[ny][nx] == ".":
            queue.append((nx, ny))

# pprint()

res = 0
for y in range(ROWS):
    for x in range(COLS):
        val = grid[y][x]
        if val in ".#":
            continue
        res += COST[val] * (1 + y + x * 1000)

print(res)
