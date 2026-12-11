import sys

lines = list(map(str.strip, sys.stdin.read().strip().splitlines()))

acc = 2026
for line in lines:
    if "if" in line:
        line += "else acc"
    exec(line)

print(acc)
