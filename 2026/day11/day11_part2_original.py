import sys

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))

INF = float("inf")
ranges = [(2026, 2026)]

for line in lines[::-1]:
    tokens = line.split()
    # acc = acc + x
    if tokens[2] == "acc":
        x = int(tokens[4])
        todo = [(a - x, b - x) for a, b in ranges]
    # acc = x - acc
    else:
        x = int(tokens[2])
        todo = [(x - b, x - a) for a, b in ranges]

    use = (-INF, INF)
    skip = None
    if "if" in line:
        y = int(tokens[-1])
        if tokens[-2] == "<":
            use = (-INF, y - 1)
            skip = (y, INF)
        else:
            assert tokens[-2] == ">"
            use = (y + 1, INF)
            skip = (-INF, y)

    neww = []
    for a, b in todo:
        a, b = max(a, use[0]), min(b, use[1])
        if a <= b:
            neww.append((a, b))
    if skip:
        for a, b in ranges:
            a, b = max(a, skip[0]), min(b, skip[1])
            if a <= b:
                neww.append((a, b))

    neww.sort()
    ranges = []
    for a, b in neww:
        if ranges and a <= ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], max(ranges[-1][1], b))
        else:
            ranges.append((a, b))

print(sum(b - a + 1 for a, b in ranges))
