import sys
from collections import Counter
from functools import reduce
from operator import itemgetter

lines = map(str.strip, sys.stdin.read().strip().splitlines())
c = Counter(lines)
s = sorted(c.items(), key=itemgetter(1), reverse=True)
print(reduce(lambda a, b: a * b, map(int, map(itemgetter(0), s[:3])), 1))
