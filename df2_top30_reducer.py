#!/usr/bin/env python3
import sys, heapq
K = 30
heap = []  # (df, word)
cur, s = None, 0
def push(df, w):
    if len(heap) < K:
        heapq.heappush(heap, (df, w))
    elif df > heap[0][0]:
        heapq.heapreplace(heap, (df, w))
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2:
        continue
    w, v = parts
    if w != cur and cur is not None:
        push(s, cur); s = 0
    cur = w
    try:
        s += int(v)
    except ValueError:
        pass
if cur is not None:
    push(s, cur)
for df, w in sorted(heap, key=lambda x: (-x[0], x[1])):
    print(f"{w}\t{df}")
