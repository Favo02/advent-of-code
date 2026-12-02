l = list(input())
l.sort(key=lambda i: "rvbgyo".index(i))

pattern = "roygbv"

res = cur = 0

for c in l:
    cur = (cur + 1) % 6
    res += 1
    while pattern[cur] != c:
        cur = (cur + 1) % 6
        res += 1

print(res)
