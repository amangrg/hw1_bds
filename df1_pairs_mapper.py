#!/usr/bin/env python3
import os, sys, re

# Try a wide set of env var names Hadoop Streaming has used for the input file:
CANDIDATES = [
    "mapreduce_map_input_file",          # MRv2 common
    "mapreduce.map.input.file",          # dotted variant (some builds export both)
    "map_input_file",                    # MRv1 env name
    "map.input.file",                    # dotted MRv1
    "mapred_input_file",                 # very old
    "mapred.input.file",                 # dotted very old
    "mapreduce_map_input_split_file",    # combine/split variants
    "mapreduce.task.input.file",         # seen on some builds
    "mapreduce.input.file",
]
DOC = None
for k in CANDIDATES:
    v = os.environ.get(k)
    if v:
        DOC = v
        break
if not DOC:
    DOC = "unknown"

# Letters only by default; switch to r"[a-z0-9]+" if you want digits.
WORD = re.compile(r"[a-z]+")
buf = sys.stdin.buffer

while True:
    b = buf.readline()
    if not b:
        break
    line = b.decode("utf-8", "ignore").lower()
    for w in WORD.findall(line):
        print(f"{w}\t{DOC}")
