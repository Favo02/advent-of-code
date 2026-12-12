import sys
from heapq import heappop, heappush

lines = list(map(str.strip, sys.stdin.read().strip().split("\n\n")))
rooms = {}
for i in range(0, len(lines), 3):
    name = lines[i][-3]
    rec = lines[i + 1].splitlines()
    mun = lines[i + 2].splitlines()
    rooms[name] = (rec, mun)

N = len(rooms["T"][0])
SIZE = len(rooms["T"][1])
INF = float("inf")
M = SIZE // 2

doors = [(M, 0), (M, SIZE - 1), (0, M), (SIZE - 1, M)]

steps = {}
for name, (rec, mun) in rooms.items():
    steps[name] = []
    for sy, sx in doors:
        dist = {(sy, sx): 0}
        queue = [(sy, sx)]
        for y, x in queue:
            for dx, dy in ((0, +1), (0, -1), (+1, 0), (-1, 0)):
                nx = x + dx
                ny = y + dy
                if not (0 <= nx < SIZE):
                    continue
                if not (0 <= ny < SIZE):
                    continue
                if mun[ny][nx] != ".":
                    continue
                if (ny, nx) in dist:
                    continue
                dist[(ny, nx)] = dist[(y, x)] + 1
                queue.append((ny, nx))
        steps[name].append([dist.get(door, INF) for door in doors])

# print("stps")
# print(steps)

ends = [(N // 2, 0, 0), (N // 2, N - 1, 1), (0, N // 2, 2), (N - 1, N // 2, 3)]
# for _ in range(2):
for _ in range(9):
    new_steps = {}
    for name, (rec, mun) in rooms.items():
        new_steps[name] = []
        for start in ends:
            best = {start: 0}
            heap = [(0, start)]
            while heap:
                d, (r, col, k) = heappop(heap)
                if d > best[(r, col, k)]:
                    continue

                nexts = [((r, col, j), steps[rec[r][col]][k][j]) for j in range(4)]

                if k == 0 and col > 0:
                    nexts.append(((r, col - 1, 1), 1))
                if k == 1 and col < N - 1:
                    nexts.append(((r, col + 1, 0), 1))
                if k == 2 and r > 0:
                    nexts.append(((r - 1, col, 3), 1))
                if k == 3 and r < N - 1:
                    nexts.append(((r + 1, col, 2), 1))

                for node, w in nexts:
                    if d + w < best.get(node, INF):
                        best[node] = d + w
                        heappush(heap, (d + w, node))

            # print("  ", best)
            new_steps[name].append([best.get(end, INF) for end in ends])
            # print(new_steps)

    steps = new_steps

print(steps["T"][0][1])
