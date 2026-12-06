#!/usr/bin/env python3
"""Word error rate between reference and hypothesis (lower-cased, punctuation stripped).

usage: wer.py REF_TEXT_OR_FILE HYP_TEXT_OR_FILE [--max 0.2]     (pass @file to read a file)
       wer.py --pairs pairs.tsv [--max 0.2]                       (ref<TAB>hyp per line; prints corpus WER)
"""
import re, sys


def words(s):
    return re.sub(r"[^\w\s']", " ", s.lower()).split()


def dist(r, h):
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)]


def arg(x):
    return open(x[1:]).read() if x.startswith("@") else x


a = sys.argv[1:]
mx = float(a[a.index("--max") + 1]) if "--max" in a else None
if "--pairs" in a:
    errs = refs = 0
    for line in open(a[a.index("--pairs") + 1]):
        if "\t" in line:
            r, h = line.rstrip("\n").split("\t", 1)
            errs += dist(words(r), words(h)); refs += len(words(r))
    w = errs / max(refs, 1)
else:
    r, h = words(arg(a[0])), words(arg(a[1]))
    w = dist(r, h) / max(len(r), 1)
print("WER %.3f" % w)
sys.exit(1 if mx is not None and w > mx else 0)
