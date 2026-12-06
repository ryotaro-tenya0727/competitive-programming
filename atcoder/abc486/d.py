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

monsters = []

for i in range(N - 1):
    l, p = imap()
    monsters.append((l, p))

LN, PN = imap()

if LN > N:
    print(-1)
    exit()

dp = [10**15 for i in range(LN)]
dp[0] = 0
for i in range(N - 1):
    ndp = copy(dp)
    t = i + 1
    l, p = monsters[i]
    for j in range(l, min(t, LN - 1) + 1):
        ndp[j] = min(ndp[j], dp[j - 1] + p)

    dp = ndp

print(dp[LN - 1] + PN if dp[LN - 1] != 10**15 else -1)
