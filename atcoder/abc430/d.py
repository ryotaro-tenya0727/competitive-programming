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
X = ilist()
sl = SortedList()
sl.add(0)
sl.add(-10**20)
sl.add(10**20)
ans = 0

for i in range(N):
    sl.add(X[i])
    if i == 0:
        ans += abs(X[i] - sl[1]) * 2

    else:
        t = sl.index(X[i])

        if t == len(sl) - 2:
            ans += (sl[-2] - sl[-3])
            if sl[-2] - sl[-3] < sl[-3] - sl[-4]:
                ans += (sl[-2] - sl[-3])
                ans -= (sl[-3] - sl[-4])

        else:
            ans -= min(sl[t + 2] - sl[t + 1], sl[t + 1] - sl[t - 1])
            ans += min(sl[t + 2] - sl[t + 1], sl[t + 1] - sl[t])
            ans -= min(sl[t + 1] - sl[t - 1], sl[t - 1] - sl[t - 2])
            ans += min(sl[t] - sl[t - 1], sl[t - 1] - sl[t - 2])
            ans += min(sl[t] - sl[t - 1], sl[t + 1] - sl[t])
            # ans += sl[t] - sl[t - 1]
            # ans += sl[t + 1] - sl[t]
            # ans -= sl[t + 1] - sl[t - 1]
    print(ans)
