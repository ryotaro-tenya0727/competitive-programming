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


H, W = imap()
S = [input() for _ in range(H)]
str_list = defaultdict(list)
re = [[False] * W for _ in range(H)]

for i in range(H):
    for j in range(W):
        if S[i][j].islower():
            str_list[S[i][j]].append((i, j))

dq = deque([(0, 0, 0)])
re[0][0] = True

while dq:
    x, y, cnt = dq.popleft()

    if x == H - 1 and y == W - 1:
        print(cnt)
        exit()

    for dx, dy in dr:
        nx, ny = x + dx, y + dy

        if not (0 <= nx < H and 0 <= ny < W):
            continue
        if re[nx][ny] or S[nx][ny] == "#":
            continue

        dq.append((nx, ny, cnt + 1))
        re[nx][ny] = True

    if S[x][y].islower():
        for warpx, warpy in str_list[S[x][y]]:
            if re[warpx][warpy]:
                continue

            dq.append((warpx, warpy, cnt + 1))
            re[warpx][warpy] = True

        str_list[S[x][y]].clear()

print(-1)
