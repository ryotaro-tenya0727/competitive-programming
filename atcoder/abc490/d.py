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
# from sortedcontainers import SortedSet, SortedList, SortedDict
# from atcoder.segtree import SegTree

# from atcoder.fenwicktree import FenwickTree
from copy import copy, deepcopy
# from heapq import heappush, heappop, heappush, heapify
import heapq
from typing import Sequence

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


N, M, Y = imap()
P = ilist()
g = [[] for i in range(N)]

for i in range(M):
    u, v, c = imap()
    u -= 1
    v -= 1
    c -= 1
    g[u].append((v, c))
    g[v].append((u, c))

p = []

for i in range(1 << 8):
    sump = 0
    for j in range(8):
        if (i >> j) & 1:
            sump += P[j]

    if sump <= Y:
        p.append(i)

ans = 10**15
for fp in p:
    re = [False for i in range(N)]

    dq = deque()

    dq.append((0, 0))
    re[0] = True
    while dq:
        now, cnt = dq.popleft()

        if now == N - 1:
            ans = min(ans, cnt)

        for v, c in g[now]:
            if not ((fp >> c) & 1):
                continue
            if re[v]:
                continue

            re[v] = True

            dq.append((v, cnt + 1))

print(-1 if ans == 10**15 else ans)
