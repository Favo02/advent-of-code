import sys

from z3 import Real, Solver

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))


def var(name):
    if name not in xs:
        xs[name] = Real(f"{name}_x")
        ys[name] = Real(f"{name}_y")
    return xs[name], ys[name]


xs, ys = {}, {}
s = Solver()
for line in lines:
    tokens = line.split()
    if "is at" in line:
        ax, ay = var(tokens[0])
        x, y = map(int, tokens[-1].split(","))
        s.add(ax == x, ay == y)
    if "from" in line:
        ax, ay = var(tokens[0])
        bx, by = var(tokens[-1])
        dx, dy = map(int, tokens[2].split(","))
        s.add(ax == bx + dx, ay == by + dy)
    if "between" in line:
        zx, zy = var(tokens[0])
        ax, ay = var(tokens[-3])
        bx, by = var(tokens[-1])
        s.add(2 * zx == ax + bx, 2 * zy == ay + by)

s.check()
m = s.model()
X, Y = xs["X"], ys["X"]
vx = m.eval(X, model_completion=True)
vy = m.eval(Y, model_completion=True)

print(f"{vx.as_fraction()},{vy.as_fraction()}")
