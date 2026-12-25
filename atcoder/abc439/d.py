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
cnt = defaultdict(int)
ncnt = defaultdict(int)
for a in A:
    cnt[a] += 1
    ncnt[a] += 1
ans = 0
for i in range(N):
    cnt[A[i]] -= 1
    if A[i] % 5 == 0:
        ans += cnt[(A[i] // 5) * 7] * cnt[(A[i] // 5) * 3]

for i in range(N - 1, -1, -1):
    ncnt[A[i]] -= 1
    if A[i] % 5 == 0:
        ans += ncnt[(A[i] // 5) * 7] * ncnt[(A[i] // 5) * 3]

print(ans)
