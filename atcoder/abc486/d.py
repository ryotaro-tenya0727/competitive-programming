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

p = [tuple(imap()) for _ in range(N - 1)]
LN, PN = imap()

if LN > N:
    print(-1)
    exit()

INF = 10**15
dp = [INF] * LN
dp[0] = 0

for i, (l, r) in enumerate(p, 1):

    # 戦わない場合
    ndp = dp.copy()

    # 戦う場合
    for j in range(l, min(i, LN - 1) + 1):
        ndp[j] = min(ndp[j], dp[j - 1] + r)

    dp = ndp

if dp[LN - 1] == INF:
    print(-1)
else:
    print(dp[LN - 1] + PN)
