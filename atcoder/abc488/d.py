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
from collections import Counter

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
P = ilist()

dp = [[0 for i in range(N + 5)] for i in range(30)]

for i in range(1, N + 1):
    dp[0][i] = P[i - 1]

for i in range(1, 25):
    for j in range(1, N + 1):
        dp[i][j] = dp[i - 1][dp[i - 1][j]]

cnt = Counter(dp[24][1:N + 1])
ans = 0
for v in cnt.values():
    ans += (v * (v - 1) // 2)
print(ans)
