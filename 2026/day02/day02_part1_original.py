pattern = "roygbv"

cur = 0
res = 0

for c in input():
    cur = (cur + 1) % 6
    res += 1
    while pattern[cur] != c:
        cur = (cur + 1) % 6
        res += 1

print(res)
