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
A = [ilist() for i in range(N)]

dq = deque()
dq.append((0, 0, 1))
reached = [[defaultdict(lambda: False) for i in range(N)] for i in range(N)]
while dq:
    x, y, cnt = dq.popleft()

    if x == N - 1 and y == N - 1:
        print(cnt)
        exit()

    for dx, dy in dr:
        nx, ny = x + dx, y + dy

        if not (0 <= nx <= N - 1 and 0 <= ny <= N - 1):
            continue
        if reached[nx][ny][N * x + y]:
            continue

        if cnt % 2 == 1:
            if not (A[nx][ny] < A[x][y]):
                continue
        else:
            if not (A[nx][ny] > A[x][y]):
                continue
        reached[nx][ny][N * x + y] = True

        dq.append((nx, ny, cnt + 1))

print(-1)
