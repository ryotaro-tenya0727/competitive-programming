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
A = sorted(ilist())

# A[i]より小さい有効な整数の個数
valid_cnt = [A[i] - 1 - i for i in range(N)]

for _ in range(Q):
    X, Y = imap()

    # Xより小さい有効な整数の個数
    cnt = X - 1 - bisect_left(A, X)

    k = cnt + Y

    # 飛ばす必要がある整数の個数
    skip_i = bisect_left(valid_cnt, k)

    if skip_i == 0:
        print(k)
    else:
        print(A[skip_i - 1] + k - valid_cnt[skip_i - 1])
