# ライブラリ
# https://github.com/ryotaro-tenya0727/competitive-programming
import sys

sys.setrecursionlimit(10**7)

from collections import deque
# from functools import cmp_to_key
from collections import defaultdict
from bisect import bisect_left, bisect_right
from itertools import groupby
from typing import Iterable, TypeVar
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


T = TypeVar("T")


def run_length_encode(values: Iterable[T]) -> list[tuple[T, int]]:
    return [(value, len(list(group))) for value, group in groupby(values)]


N = int(input())
S = list(input())

one_cnt = [0 for i in range(N + 1)]

for i in range(1, N + 1):
    one_cnt[i] = one_cnt[i - 1] + (1 if S[i - 1] == "1" else 0)

M = one_cnt[-1]

ans = 10**15

for i in range(1, (N - M + 1) + 1):
    right = i + M - 1

    swap = M - (one_cnt[right] - one_cnt[i - 1])
    ans = min(ans, swap)

print(ans)
