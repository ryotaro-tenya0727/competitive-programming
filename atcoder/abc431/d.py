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


N = int(input())
sumw = 0
body = 0
factors = []
W = []
for i in range(N):
    w, h, b = imap()
    body += b
    factors.append((h, b))
    sumw += w
    W.append(w)

dp = [0] * (sumw // 2 + 1)

for i in range(N):

    ndp = copy(dp)
    h, b = factors[i]
    for j in range(1, sumw // 2 + 1):

        if j - W[i] >= 0:
            ndp[j] = max(ndp[j], dp[j - W[i]] + h - b)
    dp = ndp

print(dp[-1] + body)
