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
from collections import Counter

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


N, M, C = imap()
A = ilist()

cnt = Counter(A)
sc = sorted(cnt)
lc = len(sc)

acnt = [cnt[s] for s in sc] * 3
asc = sc + [s + M for s in sc] + [s + 2 * M for s in sc]

right = lc
total = 0
ans = 0
for left in range(lc, 2 * lc):
    while total < C:
        total += acnt[right]
        right += 1

    ans += (asc[left] - asc[left - 1]) * total
    total -= acnt[left]

print(ans)
