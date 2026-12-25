# ライブラリ
# https://github.com/ryotaro-tenya0727/competitive-programming
# tsort
# https://output-zakki.com/topological_sort/#toc2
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


from collections import deque

N = int(input())
A = [a - 1 for a in ilist()]
cnt = [0 for i in range(N)]
for a in A:
    cnt[a] += 1
dq = deque()

for i in range(N):
    if cnt[i] == 0:
        dq.append(i)
ans = N
while dq:
    now = dq.popleft()
    ans -= 1
    cnt[A[now]] -= 1

    if cnt[A[now]] == 0:
        dq.append(A[now])

print(ans)
