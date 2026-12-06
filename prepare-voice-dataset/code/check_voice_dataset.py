#!/usr/bin/env python3
"""Check an LJSpeech-style TTS dataset: metadata.csv (id|text[|normalized]) + wavs/<id>.wav.

usage: check_voice_dataset.py DIR [--rate 22050] [--min-sec 1] [--max-sec 15] [--min-minutes 0]
Rules: every row has a wav; mono 16-bit at --rate; duration within bounds; text not empty; digits flagged
(write numbers as words); consent.txt present. Prints total minutes.
"""
import argparse, os, re, sys, wave

ap = argparse.ArgumentParser()
ap.add_argument("dir")
ap.add_argument("--rate", type=int, default=22050)
ap.add_argument("--min-sec", type=float, default=1.0)
ap.add_argument("--max-sec", type=float, default=15.0)
ap.add_argument("--min-minutes", type=float, default=0.0)
a = ap.parse_args()
probs, total, n = [], 0.0, 0
if not os.path.isfile(os.path.join(a.dir, "consent.txt")):
    probs.append("consent.txt missing (speaker consent is required)")
for i, line in enumerate(open(os.path.join(a.dir, "metadata.csv"), encoding="utf-8"), 1):
    parts = line.rstrip("\n").split("|")
    if len(parts) < 2 or not parts[1].strip():
        probs.append("row %d: empty text" % i)
        continue
    n += 1
    wid, text = parts[0], parts[1]
    if re.search(r"\d", text):
        probs.append("%s: digits in text (spell numbers out)" % wid)
    p = os.path.join(a.dir, "wavs", wid + ".wav")
    if not os.path.isfile(p):
        probs.append("%s: wav missing" % wid)
        continue
    with wave.open(p) as w:
        ch, sw, fr, nf = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
    dur = nf / float(fr)
    total += dur
    if ch != 1 or sw != 2:
        probs.append("%s: must be mono 16-bit" % wid)
    if fr != a.rate:
        probs.append("%s: %d Hz, expected %d" % (wid, fr, a.rate))
    if not a.min_sec <= dur <= a.max_sec:
        probs.append("%s: %.1fs outside %.0f-%.0fs" % (wid, dur, a.min_sec, a.max_sec))
if total / 60 < a.min_minutes:
    probs.append("only %.1f min of audio (need %.0f)" % (total / 60, a.min_minutes))
for x in probs:
    print("PROBLEM " + x)
print("%d clips, %.2f min, %d problems" % (n, total / 60, len(probs)))
sys.exit(1 if probs else 0)
