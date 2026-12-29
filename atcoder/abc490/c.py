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


W = int(input())
S = [list(input()) for i in range(2)]
dp = [[0 for i in range(3)] for i in range(W + 1)]

INF = -10**15
dp[0][0] = 0
dp[0][1] = INF
dp[0][2] = INF

for i in range(1, W + 1):
    dp[i][0] = max(dp[i - 1])

    if S[0][i - 1] == ".":
        dp[i][1] = max(dp[i - 1][0] + 1, dp[i - 1][2] + 1)
    if S[1][i - 1] == ".":

        dp[i][2] = max(dp[i - 1][0] + 1, dp[i - 1][1] + 1)

print(max(dp[W]))
