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


N, M = imap()
A = ilist()
A.sort()
B = ilist()
SA = [0]

for i in range(N):
    SA.append(SA[-1] + A[i])
ans = 0

for i in range(M):
    t = bisect_left(A, B[i])

    ans += SA[-1] - SA[t] - B[i] * (N - t)
    ans %= 998244353
    ans += B[i] * t - SA[t]
    ans %= 998244353

print(ans % 998244353)
