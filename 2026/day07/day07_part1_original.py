import sys
from collections import deque

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))

coords = {}
queue = deque()

for line in lines:
    tokens = line.split()
    if "is at" in line:
        x, y = map(int, tokens[-1].split(","))
        coords[tokens[0]] = x, y
    if "from" in line:
        x, y = map(int, tokens[2].split(","))
        queue.append(("from", tokens[0], (x, y), tokens[-1]))
    if "between" in line:
        queue.append(("between", tokens[0], tokens[-3], tokens[-1]))

while queue and "SHOVEL" not in coords:
    cur = queue.popleft()
    what, a, b, c = cur
    if what == "from":
        if c in coords:
            cx, cy = coords[c]
            x, y = cx + b[0], cy + b[1]
            coords[a] = (x, y)
        else:
            queue.append(cur)
    if what == "between":
        if b in coords and c in coords:
            bx, by = coords[b]
            cx, cy = coords[c]
            x, y = (bx + cx) // 2, (by + cy) // 2
            coords[a] = (x, y)
        else:
            queue.append(cur)

print(coords["SHOVEL"])
