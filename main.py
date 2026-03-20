# =================================================
# library
# =================================================

# 1. データの入れ物
from collections import deque, Counter, defaultdict 

# 2. 探索・数学系
from bisect import bisect_left, bisect_right
from itertools import permutations, combinations, product, accumulate
from functools import lru_cache
from math import gcd, sqrt, ceil, floor, isqrt

# 3. 優先度付きキュー系
from heapq import heappush, heappop, heapify

# 4. 読み込み
import sys
input = sys.stdin.readline

if hasattr(sys, 'set_int_max_str_digits'):
  sys.set_int_max_str_digits(0)

# 5. 無限大の形
inf = float('inf')
low = float('-inf')

#これ以降はほとんど使わない

# 6. 再帰上限解放（DFSや再帰DP用）
sys.setrecursionlimit(10**7)

# 7. Union-Find: グループ分け・連結判定用
class UnionFind:
  def __init__(self, n):
    self.parent = list(range(n))
    self.size = [1] * n
  def find(self, x):
    if self.parent[x] == x: return x
    self.parent[x] = self.find(self.parent[x]) # 経路圧縮
    return self.parent[x]
  def union(self, x, y):
    x, y = self.find(x), self.find(y)
    if x != y:
      if self.size[x] < self.size[y]: x, y = y, x
      self.parent[y] = x
      self.size[x] += self.size[y]
  def same(self, x, y): return self.find(x) == self.find(y)

# 8. BIT (Binary Indexed Tree): 動的累積和・転倒数用
class BIT:
  def __init__(self, n):
    self.size = n
    self.tree = [0] * (n + 1)
  def add(self, i, x): # iは1-indexed
    while i <= self.size:
      self.tree[i] += x
      i += i & -i
  def sum(self, i): # [1, i] の合計
    s = 0
    while i > 0:
      s += self.tree[i]
      i -= i & -i
    return s

# 9. Segment Tree: 区間最小値(RMQ)など (非再帰・高速版)
class SegmentTree:
  def __init__(self, arr, func=min, ie=float('inf')):
    self.n = len(arr)
    self.func = func
    self.ie = ie # 単位元
    self.size = 1 << (self.n - 1).bit_length()
    self.tree = [ie] * (2 * self.size)
    for i in range(self.n): self.tree[self.size + i] = arr[i]
    for i in range(self.size - 1, 0, -1):
      self.tree[i] = self.func(self.tree[2 * i], self.tree[2 * i + 1])
  def update(self, i, x):
    i += self.size
    self.tree[i] = x
    while i > 1:
      i >>= 1
      self.tree[i] = self.func(self.tree[2 * i], self.tree[2 * i + 1])
  def query(self, l, r): # [l, r) の範囲
    res = self.ie
    l += self.size; r += self.size
    while l < r:
      if l & 1: res = self.func(res, self.tree[l]); l += 1
      if r & 1: r -= 1; res = self.func(res, self.tree[r])
      l >>= 1; r >>= 1
    return res

# 10. 座標圧縮: 巨大な座標を 0, 1, 2... に変換
def compress(arr):
    unique_elements = sorted(list(set(arr)))
    val_to_rank = {val: i for i, val in enumerate(unique_elements)}
    return val_to_rank, unique_elements

# 11. 今の日時(?)
import datetime
now_time = datetime.datetime.now() # 現在時刻の取得
today = now_time.strftime('%Y年%m月%d日') # 現在時刻を年月曜日で表示

# 12.必要に応じて追加するスペース


# =================================================
# solving
# =================================================

def solve():
  

# =================================================
# executing
# =================================================

if __name__ == '__main__':
  solve()

