import sys

seed, start, length = list(map(str.strip, sys.stdin.read().strip().splitlines()))
seed = seed.split(": ")[1]
start = int(start.split(": ")[1])
length = int(length.split(": ")[1])

psw = list(seed)
i = 1
while len(psw) < start + length:
    psw += psw[i - 1 : i - 1 + i][::-1]
    # print("".join(psw))
    i += 1

print("".join(psw[start - 1 : start - 1 + length]))
