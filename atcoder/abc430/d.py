# ライブラリ
# https://github.com/ryotaro-tenya0727/competitive-programming
import sys

sys.setrecursionlimit(10**7)

from collections import deque
# from functools import cmp_to_key
from collections import defaultdict
from bisect import bisect_left, bisect_right
# import math
# import itertools
# import heapq

# from itertools import groupby, permutations
# import math
# from atcoder.dsu import DSU
# from functools import cache
from sortedcontainers import SortedSet, SortedList, SortedDict
# from atcoder.segtree import SegTree

# from atcoder.fenwicktree import FenwickTree
from copy import copy, deepcopy
# from heapq import heappush, heappop, heappush, heapify

dr = [
    (0, -1),
    (-1, 0),
    (0, 1),
    (1, 0),
]


def input():
    return sys.stdin.readline().strip()


def imap():
    return map(int, input().split())


def ilist():
    return list(map(int, input().split()))


N = int(input())
X = ilist()
sl = SortedList()
sl.add(0)
sl.add(X[0])
d = {0: X[0], X[0]: X[0]}
ans = 2 * X[0]
print(ans)
for x in X[1:]:

    t = bisect_left(sl, x)

    nes = sl[t - 1:t + 1]
    for y in nes:
        ans -= d[y]
        d[y] = min(abs(x - y), d[y])
        ans += d[y]

        if x in d:
            d[x] = min(abs(x - y), d[x])
        else:
            d[x] = abs(x - y)

    ans += d[x]
    print(ans)
    sl.add(x)
