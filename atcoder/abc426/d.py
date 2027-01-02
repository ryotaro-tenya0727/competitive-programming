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


from itertools import groupby
from typing import Iterable, TypeVar

T = TypeVar("T")


# 文字列や数列の連続する同じ値を (値, 個数) に圧縮する。
# 例: run_length_encode("aaabb") == [("a", 3), ("b", 2)]。
# 離れた位置の同じ値はまとめない。
def run_length_encode(values: Iterable[T]) -> list[tuple[T, int]]:
    return [(value, len(list(group))) for value, group in groupby(values)]


T = int(input())

for i in range(T):
    N = int(input())
    S = [int(v) for v in list(input())]
    rle = run_length_encode(S)
    cnt = defaultdict(int)
    for k, v in rle:
        cnt[k] += v

    ans = 10**15
    for k, v in rle:
        pcnt = copy(cnt)
        pcnt[k] -= v
        ans = min(ans, 2 * pcnt[k] + pcnt[k ^ 1])
    print(ans)
