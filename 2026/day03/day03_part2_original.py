import sys
from collections import defaultdict

grid = list(map(str.strip, sys.stdin.read().strip().splitlines()))
COLS, ROWS = len(grid[0]), len(grid)

print(ROWS, COLS)

col = defaultdict(int)
row = defaultdict(int)

res = 0

for y in range(ROWS):
    for x in range(COLS):
        if grid[y][x] != "#":
            continue

        size = 1
        while size < min(ROWS, COLS):
            rot = 0
            while True:
                if not 0 <= y + size < ROWS:
                    break
                if not 0 <= y + rot < ROWS:
                    break
                if not 0 <= y + size + rot < ROWS:
                    break
                if not 0 <= x - rot < COLS:
                    break
                if not 0 <= x + size < COLS:
                    break
                if not 0 <= x + size - rot < COLS:
                    break
                if (
                    grid[y + size][x - rot]
                    == grid[y + rot][x + size]
                    == grid[y + size + rot][x + size - rot]
                    == "#"
                ):
                    res += 1
                rot += 1
            size += 1

print(res)
