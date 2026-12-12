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
g = [[] for i in range(N)]

for i in range(N - 1):
    u, v = imap()
    u -= 1
    v -= 1
    g[u].append(v)
    g[v].append(u)

ans = [False] * N

cnt = defaultdict(int)


def f(now, frm, is_already):

    cnt[A[now]] += 1
    if cnt[A[now]] >= 2 or is_already:
        ans[now] = True
        is_already = True

    for v in g[now]:
        if frm == v:
            continue

        f(v, now, is_already)
    cnt[A[now]] -= 1


f(0, -1, False)

for i in range(N):
    if ans[i]:
        print("Yes")
    else:
        print("No")
