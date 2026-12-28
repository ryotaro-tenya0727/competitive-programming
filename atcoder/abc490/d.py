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
import heapq
from typing import Sequence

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


N, M, Y = imap()
P = ilist()
g = [[] for i in range(N)]

for i in range(M):
    u, v, c = imap()
    u -= 1
    v -= 1
    c -= 1
    g[u].append((v, P[c]))
    g[v].append((u, P[c]))
    print("P", P)
    print("c", c, "P[c - 1]", P[c - 1])

anscnt = [0] * N


def dijkstra(graph: Sequence[Sequence[tuple[int, int]]],
             start: int) -> list[int]:
    inf = 10**30
    distance = [inf] * len(graph)
    distance[start] = 0
    queue = [(0, start, 0)]

    while queue:
        current_distance, vertex, cnt = heapq.heappop(queue)
        anscnt[vertex] = cnt
        if current_distance != distance[vertex]:
            continue

        for next_vertex, weight in graph[vertex]:
            next_distance = current_distance + weight
            if next_distance >= distance[next_vertex]:
                continue

            if next_distance > Y:
                continue
            distance[next_vertex] = next_distance
            heapq.heappush(queue, (next_distance, next_vertex, cnt + 1))

    return distance


d = dijkstra(g, 0)
print(d)
print(anscnt[N - 1] if anscnt[N - 1] != 10**30 else -1)
