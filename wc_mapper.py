#!/usr/bin/env python3
import sys, re
WORD = re.compile(r"[a-z]+")
buf = sys.stdin.buffer
while True:
    b = buf.readline()
    if not b:
        break
    line = b.decode("utf-8", "ignore").lower()
    for w in WORD.findall(line):
        print(f"{w}\t1")
