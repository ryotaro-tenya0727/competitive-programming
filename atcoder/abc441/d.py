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


N, M, L, S, T = imap()

g = [[] for i in range(N)]

for i in range(M):
    u, v, c = imap()
    u -= 1
    v -= 1
    g[u].append((v, c))

ans = set()


def f(now, cost, edge_cnt):
    if edge_cnt == L:
        if S <= cost <= T:
            ans.add(now + 1)
        return

    for v, n_cost in g[now]:
        f(v, cost + n_cost, edge_cnt + 1)


f(0, 0, 0)
print(*sorted(ans))
