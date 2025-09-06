#!/usr/bin/env python3
import os, sys, re
DOC = (os.environ.get("mapreduce_map_input_file") or
       os.environ.get("map_input_file") or
       os.environ.get("mapred_input_file") or
       os.environ.get("mapreduce_map_input_split_file") or
       "unknown")
WORD = re.compile(r"[a-z]+")
buf = sys.stdin.buffer
while True:
    b = buf.readline()
    if not b:
        break
    line = b.decode("utf-8", "ignore").lower()
    for w in WORD.findall(line):
        print(f"{DOC}\t{w}")
