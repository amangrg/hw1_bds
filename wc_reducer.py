#!/usr/bin/env python3
import sys
cur, s = None, 0
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2:
        continue
    k, v = parts
    if k != cur and cur is not None:
        print(f"{cur}\t{s}")
        s = 0
    cur = k
    try:
        s += int(v)
    except ValueError:
        pass
if cur is not None:
    print(f"{cur}\t{s}")
