#!/usr/bin/env python3
import sys
cur_doc = None
seen_words = set()
def flush():
    global cur_doc, seen_words
    if cur_doc is None:
        return
    for w in seen_words:
        print(f"{w}\t1")
    seen_words.clear()
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t", 1)
    if len(parts) != 2:
        continue
    doc, w = parts
    if doc != cur_doc:
        flush()
        cur_doc = doc
    seen_words.add(w)
flush()
