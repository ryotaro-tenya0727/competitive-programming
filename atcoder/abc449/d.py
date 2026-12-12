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


L, R, D, U = imap()

ans = 0
# x固定 縦方向を数える

for i in range(L, R + 1):
    if i == 0 or i % 2 != 0:
        continue

    top = min(abs(i) - 1, U)
    bottom = max(D, -abs(i) + 1)
    ans += max(0, top - bottom + 1)

# y固定

for i in range(D, U + 1):
    if i == 0 or i % 2 != 0:
        continue
    t = abs(i)
    right = min(R, t)
    left = max(L, -t)

    ans += max(0, right - left + 1)

if L <= 0 <= R and D <= 0 <= U:
    ans += 1

print(ans)
