import sys
from collections import defaultdict, deque

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))
graph = defaultdict(list)

for line in lines:
    a, bs = line.split("-")
    a = int(a)
    bs = list(map(int, bs.split(",")))
    for b in bs:
        graph[a].append(b)
        graph[b].append(a)

border = set()
corners = set()
for a, bs in graph.items():
    if len(bs) == 3:
        border.add(a)
    if len(bs) == 2:
        corners.add(a)


def bfs(start):
    queue = deque()
    seen = set()
    dists = {}
    queue.append(start)
    dists[start] = 0

    while queue:
        cur = queue.popleft()
        if cur in seen:
            continue
        seen.add(cur)

        for adj in graph[cur]:
            if adj not in seen:
                queue.append(adj)
                dists[adj] = dists[cur] + 1
            else:
                assert dists[adj] <= dists[cur] + 1
    return dists


for p in graph:
    dists = bfs(p)
    dmids = [dists[m] for m in corners]
    # print(dmids)
    if all(d == dmids[0] for d in dmids):
        print(p)
        break
