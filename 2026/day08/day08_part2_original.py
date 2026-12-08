import sys
from bisect import bisect_right

seed, start, length = list(map(str.strip, sys.stdin.read().strip().splitlines()))
seed = seed.split(": ")[1]
start = int(start.split(": ")[1]) + 100000000000000
length = int(length.split(": ")[1])

psw = list(seed)
lenn = len(psw)
sizes = [len(psw)]
i = 1
while lenn < start + length:
    # print("".join(psw), len(psw))
    lenn += i
    sizes.append(lenn)
    # psw += psw[i - 1 : i - 1 + i][::-1]
    i += 1
i -= 1
# print("".join(psw), len(psw))
# print(sizes)


def solve(pos):
    # print("solve", pos)
    round = bisect_right(sizes, pos)
    if pos < len(seed):
        return seed[pos]
    offset = pos % (round * (round - 1) // 2 + len(seed)) + 1
    # print(f"{round=} {offset=}")
    return solve(round - 1 + (round - offset))


res = []
for i in range(start, start + length):
    res.append(solve(i - 1))

print("".join(res))
