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
g = [[] for i in range(N)]

for i in range(M):
    x, y = imap()
    x -= 1
    y -= 1
    g[y].append(x)
Q = int(input())
st = set()
for i in range(Q):
    n, v = imap()
    v -= 1
    if n == 1:

        if v in st:
            continue
        dq = deque([v])
        st.add(v)
        while dq:
            now = dq.popleft()
            for t in g[now]:
                if t in st:
                    continue
                st.add(t)
                dq.append(t)
    else:

        if v in st:
            print("Yes")
        else:
            print("No")
