import sys

poss = "roygbv"

lines = list(map(list, map(str.strip, sys.stdin.readlines())))


def fill(string, i):
    if i == len(string):
        yield string
    elif string[i] != "?":
        yield from fill(string, i + 1)
    else:
        for p in poss:
            string[i] = p
            yield from fill(string.copy(), i + 1)


def rep(string):
    for size in range(1, len(string)):
        if all(
            s == string[: min(size, len(s))]
            for s in (
                string[i * size : (i + 1) * size]
                for i in range((len(string) // size) + 1)
            )
            if s
        ):
            return size
    return float("inf")


res = 0
for i, line in enumerate(lines):
    best = len(line)
    for f in fill(line, 0):
        best = min(best, rep("".join(f)))
    res += best

print(res)
