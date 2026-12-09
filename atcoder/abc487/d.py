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


N, M = imap()
S = [tuple(map(int, input().split())) for _ in range(N)]
T = {tuple(map(int, input().split())) for _ in range(M)}

# Sの両端
sr_min, sc_min = min(S)
sr_max, sc_max = max(S)

# Tの両端
tr_min, tc_min = min(T)
tr_max, tc_max = max(T)

# 1回目：最小の座標を合わせる
dr1 = tr_min - sr_min
dc1 = tc_min - sc_min

# 2回目：最大の座標を合わせる
dr2 = tr_max - sr_max
dc2 = tc_max - sc_max

# スタンプを2回押す
painted = set()

for r, c in S:
    painted.add((r + dr1, c + dc1))
    painted.add((r + dr2, c + dc2))

# 塗ったマスと目標が完全に一致するか
if painted == T:
    print(2)
    print(dr1, dc1)
    print(dr2, dc2)
else:
    print(-1)
