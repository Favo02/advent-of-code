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
        while True:
            try:
                if (
                    grid[y + size][x]
                    == grid[y][x + size]
                    == grid[y + size][x + size]
                    == "#"
                ):
                    res += 1
            except IndexError:
                break
            size += 1
print(res)
