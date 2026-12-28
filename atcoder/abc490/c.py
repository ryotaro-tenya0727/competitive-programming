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
P = []
now = 0
ans = 0
for i in range(W):
    if S[0][i] == "#" and S[1][i] == "#":
        continue

#         if i < W - 1 and S[now][i + 1] == "#":
#             now ^= 1
#         continue
#     if S[now][i] == ".":
#         ans += 1

#         now ^= 1

# mnow = 1
# ans2 = 0
# for i in range(W):
#     if S[0][i] == "#" and S[1][i] == "#":
#         if i < W - 1 and S[mnow][i + 1] == "#":
#             mnow ^= 1
#         continue
#     if S[mnow][i] == ".":
#         ans2 += 1

#         mnow ^= 1
