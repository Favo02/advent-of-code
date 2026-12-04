import sys

poss = "roygbv"

line = sys.stdin.read().strip().replace("\n", "")

for size in range(1, len(line) + 1):
    buckets = [set() for _ in range(size)]
    tokens = [line[i * size : (i + 1) * size] for i in range((len(line) // size) + 1)]
    for token in tokens:
        for i, c in enumerate(token):
            buckets[i].add(c)
    if all(len(b - {"?"}) <= 1 for b in buckets):
        print(size)
        break
