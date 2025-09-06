#!/usr/bin/env python3
import sys

cur_word = None
seen_docs = set()

def flush():
    if cur_word is None:
        return
    # emit one "1" per unique document
    for _ in seen_docs:
        print(f"{cur_word}\t1")
    seen_docs.clear()

for line in sys.stdin:
    parts = line.rstrip("\n").split("\t", 1)
    if len(parts) != 2:
        continue
    w, doc = parts
    if w != cur_word:
        flush()
        cur_word = w
    seen_docs.add(doc)

flush()
