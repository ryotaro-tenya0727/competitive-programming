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

S = set()
T = []

for i in range(N):
    S.add(tuple(imap()))

for i in range(M):
    T.append(tuple(imap()))

S = sorted(S)
T.sort()

rsmin, csmin = min(S)
rsmax, csmax = max(S)

rtmin, ctmin = min(T)
rtmax, ctmax = max(T)

diffminr, diffminc = (rtmin - rsmin, ctmin - csmin)
diffmaxr, diffmaxc = (rtmax - rsmax, ctmax - csmax)

news = set()

for s in S:
    news.add((s[0] + diffminr, s[1] + diffminc))

for s in S:
    news.add((s[0] + diffmaxr, s[1] + diffmaxc))

if T == sorted(news):
    print(2)
    print(diffminr, diffminc)
    print(diffmaxr, diffmaxc)
else:
    print(-1)
