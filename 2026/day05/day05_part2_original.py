import sys

sys.setrecursionlimit(10**6)

line = input().split()
buttons = []
for b in line:
    b = b[1:-1]
    # print(b)
    if "*" in b:
        num = int(b.replace("*", ""))
        buttons.append(lambda n, num=num: n * num)
    elif "/" in b:
        num = b.replace("/", "")
        buttons.append(lambda n, num=num: n // int(num))
    elif "->" in b:
        fromm = b.split("->")[0]
        too = b.split("->")[1]
        buttons.append(lambda n, fromm=fromm, too=too: int(str(n).replace(fromm, too)))
    elif b == "oct":
        buttons.append(lambda n: int(oct(n)[2:]))
    elif b == "bksp":
        buttons.append(lambda n: int(str(n)[:-1] or 0))
    else:
        buttons.append(lambda n, b=b: int(str(n) + b))


poss = set()


def solve(n):
    # print(n)
    for b in buttons:
        c = b(n)
        # print("c", c)
        if c > 9999:
            continue
        if c in poss:
            continue
        poss.add(c)
        solve(c)


solve(0)
print(sum(poss))
