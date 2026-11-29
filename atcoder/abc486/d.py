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
costs = [tuple(imap()) for i in range(N - 1)]
LN, COSTN = imap()

if LN > N:
    print(-1)
    exit()

INF = 10**15
dp = [INF for i in range(LN)]
dp[0] = 0
for i in range(N - 1):
    l, cost = costs[i]

    ndp = copy(dp)
    t = i + 1

    for j in range(l, min(t + 1, LN)):

        ndp[j] = min(dp[j], dp[j - 1] + cost)
    dp = ndp

if dp[LN - 1] == 10**15:
    print(-1)
else:
    print(dp[LN - 1] + COSTN)
