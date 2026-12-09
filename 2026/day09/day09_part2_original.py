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

WALK = {
    "-": {(1, 0), (-1, 0)},
    "|": {(0, 1), (0, -1)},
    "F": {(1, 0), (0, 1)},
    "L": {(1, 0), (0, -1)},
    "J": {(-1, 0), (0, -1)},
    "7": {(-1, 0), (0, 1)},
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
    if len(available) == 1:
        return True, available.pop()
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
# print("done easy part")
# print("dots", sum(line.count(".") for line in grid))


cells = [(x, y) for y in range(ROWS) for x in range(COLS) if grid[y][x] != "#"]
N = len(cells)

maybe = {}
on = {}
for x, y in cells:
    if grid[y][x] != ".":
        maybe[(x, y)] = set(WALK[grid[y][x]])
    else:
        maybe[(x, y)] = set()
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < COLS):
                continue
            if not (0 <= ny < ROWS):
                continue
            if grid[ny][nx] == "." or grid[ny][nx] in DIRS[(-dx, -dy)]:
                maybe[(x, y)].add((dx, dy))
    on[(x, y)] = set()

unionfind = {c: c for c in cells}
count = 0
backtrack = []
queue = deque()


def turn_off(c, d):
    if d not in maybe[c]:
        return True
    if d in on[c]:
        return False
    n = (c[0] + d[0], c[1] + d[1])
    maybe[c].discard(d)
    maybe[n].discard((-d[0], -d[1]))
    backtrack.append((c, d))
    queue.append(c)
    queue.append(n)
    return True


def turn_on(c, d):
    global count
    if d in on[c]:
        return True
    if d not in maybe[c]:
        return False
    n = (c[0] + d[0], c[1] + d[1])
    if len(on[c]) == 2 or len(on[n]) == 2:
        return False
    ea, eb = unionfind[c], unionfind[n]
    if ea == n and count != N - 1:
        return False
    on[c].add(d)
    on[n].add((-d[0], -d[1]))
    backtrack.append((c, d, ea, unionfind[ea], eb, unionfind[eb]))
    unionfind[ea], unionfind[eb] = eb, ea
    count += 1
    queue.append(c)
    queue.append(n)
    if count < N - 1:
        for e in list(maybe[ea]):
            if (ea[0] + e[0], ea[1] + e[1]) == eb and e not in on[ea]:
                return turn_off(ea, e)
    return True


def undo(mark):
    global count
    while len(backtrack) > mark:
        t = backtrack.pop()
        c, d = t[0], t[1]
        n = (c[0] + d[0], c[1] + d[1])
        if len(t) == 2:
            maybe[c].add(d)
            maybe[n].add((-d[0], -d[1]))
        else:
            _, _, ea, oa, eb, ob = t
            on[c].discard(d)
            on[n].discard((-d[0], -d[1]))
            unionfind[ea], unionfind[eb] = oa, ob
            count -= 1


def assume(c, d, used):
    ok = turn_on(c, d) if used else turn_off(c, d)
    if not ok:
        queue.clear()
        return False
    while queue:
        cur = queue.popleft()
        valid = True
        if len(maybe[cur]) < 2 or len(on[cur]) > 2:
            valid = False
        elif len(on[cur]) == 2:
            for dd in list(maybe[cur] - on[cur]):
                if not turn_off(cur, dd):
                    valid = False
        elif len(maybe[cur]) == 2:
            for dd in list(maybe[cur] - on[cur]):
                if not turn_on(cur, dd):
                    valid = False
        if not valid:
            queue.clear()
            return False
    return True


def solve():
    # (index, cell, direction, isused, trail mark)
    stack = deque()
    i = 0
    ok = True
    while True:
        if ok:
            while i < N and len(maybe[cells[i]]) == len(on[cells[i]]):
                i += 1
            if i == N:
                return True
            c = cells[i]
            d = next(iter(maybe[c] - on[c]))
            stack.append((i, c, d, True, len(backtrack)))
            ok = assume(c, d, True)
        else:
            while stack:
                i, c, d, used, mark = stack.pop()
                undo(mark)
                if used:
                    stack.append((i, c, d, False, mark))
                    ok = assume(c, d, False)
                    break
            else:
                return False


# pprint()
solve()

rev = {frozenset(v): k for k, v in WALK.items()}
p = {c: rev[frozenset(on[c])] for c in cells if grid[c[1]][c[0]] == "."}

res = 0
for y in range(ROWS):
    for x in range(COLS):
        val = grid[y][x]
        if val == ".":
            val = p.get((x, y), ".")
        # print(val, end="")
        assert val != "."
        if val in ".#":
            continue
        res += COST[val] * (1 + y + x * 1000)
    # print()

print(res)
