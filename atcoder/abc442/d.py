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


N, Q = imap()
A = ilist()
A.insert(0, 0)
S = [0]

for i in range(1, N + 1):
    S.append(S[-1] + A[i])

for i in range(Q):

    n = ilist()

    if n[0] == 1:
        x = n[1]
        t = A[x + 1] - A[x]
        S[x] = S[x] + t
        A[x], A[x + 1] = A[x + 1], A[x]

    else:
        l, r = n[1], n[2]

        print(S[r] - S[l - 1])
