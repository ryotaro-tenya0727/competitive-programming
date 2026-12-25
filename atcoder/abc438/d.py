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
A = ilist()
B = ilist()
C = ilist()

dp = [[-float("inf")] * 3 for _ in range(N)]

dp[0][0] = A[0]

for i in range(1, N):
    dp[i][0] = dp[i - 1][0] + A[i]
    dp[i][1] = max(dp[i - 1][0], dp[i - 1][1]) + B[i]
    dp[i][2] = max(dp[i - 1][1], dp[i - 1][2]) + C[i]

print(dp[N - 1][2])
