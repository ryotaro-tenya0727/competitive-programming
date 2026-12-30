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
sumbody = 0
H = []
B = []
W = []
for i in range(N):
    w, h, b = imap()
    sumw += w
    sumbody += b
    W.append(w)
    H.append(h)
    B.append(b)

dp = [[0] * (sumw // 2 + 1) for i in range(N + 1)]

for i in range(1, N + 1):
    for j in range(1, sumw // 2 + 1):

        if j - W[i - 1] >= 0:
            dp[i][j] = max(dp[i - 1][j - W[i - 1]] + H[i - 1] - B[i - 1],
                           dp[i][j])

        dp[i][j] = max(dp[i][j], dp[i - 1][j])

print(sumbody + dp[N][sumw // 2])
