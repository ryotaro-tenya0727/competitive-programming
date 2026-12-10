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
clouds = [[0 for i in range(2010)] for i in range(2010)]


def imos_add_2d(A, u, l, d, r, x=1):
    A[u][l] += x
    A[u][r + 1] -= x
    A[d + 1][l] -= x
    A[d + 1][r + 1] += x


def build_cumsum_2d(A, H, W):
    # 横方向
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            A[i][j] += A[i][j - 1]

    # 縦方向
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            A[i][j] += A[i - 1][j]


K = []
for i in range(N):
    u, d, l, r = imap()
    K.append((u, l, d, r))

    imos_add_2d(clouds, u, l, d, r)
zerocnt = 0

build_cumsum_2d(clouds, 2000, 2000)

for i in range(1, 2001):
    for j in range(1, 2001):
        if clouds[i][j] == 0:
            zerocnt += 1

for i in range(1, 2001):
    for j in range(1, 2001):
        if clouds[i][j] != 1:
            clouds[i][j] = 0

build_cumsum_2d(clouds, 2000, 2000)


def rect_sum_2d(A, u, l, d, r):
    return A[d][r] - A[u - 1][r] - A[d][l - 1] + A[u - 1][l - 1]


for k in K:
    u, l, d, r = k
    print(zerocnt + rect_sum_2d(clouds, u, l, d, r))
