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


T = int(input())

for i in range(T):
    N, M, K = imap()
    S = list(input())

    g = [[] for i in range(N)]

    for i in range(M):
        u, v = imap()
        u -= 1
        v -= 1
        g[u].append(v)
    dp = [[False] * N for i in range(2 * K + 1)]
    for i in range(N):
        dp[2 * K][i] = True if S[i] == "A" else False

    for i in range(2 * K - 1, -1, -1):
        for j in range(N):

            for v in g[j]:
                if not dp[i + 1][v]:
                    dp[i][j] = True
                    break
    if dp[0][0]:
        print("Alice")
    else:
        print("Bob")
