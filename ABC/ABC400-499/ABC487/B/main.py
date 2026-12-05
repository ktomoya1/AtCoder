import sys
import math
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import lru_cache
from heapq import heappop, heappush
from itertools import accumulate, combinations, permutations, product

from atcoder.dsu import DSU
from atcoder.fenwicktree import FenwickTree
from atcoder.lazysegtree import LazySegTree
from atcoder.segtree import SegTree

input = sys.stdin.readline


def main():
    a, b = input().split()
    a = float(a)
    b = float(b)
    sum = 0
    for i in range(50):
        if (sum >= b):
            print(i)
            return
        else:
            sum += a
            a /= 2
    print(-1)
    pass


if __name__ == "__main__":
    main()
