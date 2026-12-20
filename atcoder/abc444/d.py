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

d = [0 for i in range(4 * (10**5 + 1))]

for i in range(N):
    d[1] += 1
    d[A[i] + 1] -= 1

for j in range(4 * 10**5):
    d[j] += d[j - 1]

for i in range(1, 4 * 10**5):
    if d[i] >= 10:
        amari = d[i] % 10
        syo = d[i] // 10
        d[i] = amari
        d[i + 1] += syo

while d[-1] == 0:
    d.pop()

print("".join(str(v) for v in reversed(d[1:])))
