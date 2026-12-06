import sys
from collections import defaultdict, deque
from math import sqrt

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))
graph = defaultdict(set)

for line in lines:
    a, bs = line.split("-")
    a = int(a)
    bs = list(map(int, bs.split(",")))
    for b in bs:
        graph[a].add(b)
        graph[b].add(a)

# print(graph)

corners = set()
border = set()
for a, bs in graph.items():
    if len(bs) == 2:
        corners.add(a)
    if len(bs) == 3:
        border.add(a)

# print(corners)

SIZE = int(sqrt(len(graph)))
# print(SIZE)

coords = {}

start = next(iter(corners))
s1, s2 = graph[start]
coords[start] = (0, 0)
coords[s1] = (1, 0)
coords[s2] = (0, 1)

cur = s1
stop = False
while not stop:
    for adj in graph[cur]:
        if adj in coords:
            continue
        if adj not in border | corners:
            continue
        coords[adj] = (coords[cur][0] + 1, coords[cur][1])
        if adj in corners:
            stop = True
        cur = adj

cur = s2
stop = False
while not stop:
    for adj in graph[cur]:
        if adj in coords:
            continue
        if adj not in border | corners:
            continue
        coords[adj] = (coords[cur][0], coords[cur][1] + 1)
        if adj in corners:
            stop = True
        cur = adj


# print("border done")


def fill(n):
    if n in coords:
        return
    # print("filling", n)
    a, b = [adj for adj in graph[n] if adj in coords]
    # print("  using", a, b)
    x1, y1 = coords[a]
    x2, y2 = coords[b]
    # print("  ", x1, y1, x2, y2)
    if (x1 + 1, y1) == (x2, y2 + 1):
        coords[n] = (x1 + 1, y1)
    else:
        assert (x1, y1 + 1) == (x2 + 1, y2)
        coords[n] = (x1, y1 + 1)


queue = deque()
queue.append(s1)
queue.append(s2)
seen = set()
seen.add(start)
while queue:
    x = queue.popleft()
    if x in seen:
        continue
    seen.add(x)
    # print(x, len(queue))
    fill(x)
    for adj in graph[x]:
        queue.append(adj)

# print("grid done")
# print(coords)
assert len(set(coords.values())) == len(coords) == SIZE * SIZE

known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

transf = [
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (x, -y),
    lambda x, y: (-x, y),
    lambda x, y: (y, x),
    lambda x, y: (-y, -x),
]

for t in transf:
    x1, y1 = t(*coords[1])
    dx, dy = known[1][0] - x1, known[1][1] - y1

    def place(i):
        x, y = t(*coords[i])
        return (x + dx, y + dy)

    if all(place(id) == xy for id, xy in known.items()):
        print(*place(2026), sep=",")
        break
