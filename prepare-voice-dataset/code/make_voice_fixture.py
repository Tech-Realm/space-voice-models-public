#!/usr/bin/env python3
"""Synthetic LJSpeech-style dataset of tones (no real voice). usage: make_voice_fixture.py DIR good|bad"""
import math, os, struct, sys, wave

d, mode = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(d, "wavs"), exist_ok=True)


def tone(path, sec, rate=22050, ch=1):
    with wave.open(path, "w") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 220 * i / rate))) * ch for i in range(int(sec * rate))))


rows = [("c01", "the quick brown fox jumps over the lazy dog", 2.0), ("c02", "we deliver groceries across the city", 3.0),
        ("c03", "please hold while we connect your call", 2.5)]
for wid, _, sec in rows:
    tone(os.path.join(d, "wavs", wid + ".wav"), sec)
meta = ["%s|%s|%s" % (w, t, t) for w, t, _ in rows]
open(os.path.join(d, "consent.txt"), "w").write("synthetic test tones, no speaker\n")
if mode == "bad":
    tone(os.path.join(d, "wavs", "c04.wav"), 2.0, rate=44100)
    tone(os.path.join(d, "wavs", "c05.wav"), 0.3)
    meta += ["c04|order number 42 is ready|", "c05|hi|", "c06|missing file here|"]
    os.remove(os.path.join(d, "consent.txt"))
open(os.path.join(d, "metadata.csv"), "w").write("\n".join(meta) + "\n")
print("voice fixture", mode)
