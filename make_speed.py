"""Turn the seven-version bench output into speed.csv (rounds averaged).

    py make_speed.py <bench output file> [more files ...]

Lines look like "v3 [0 1 2 3 4 5 6] N=20    steady tick 0.39 ms | drag plain node 3.79 (+3.40) | ...".
"""
import collections
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
NAMES = {"steady tick": "Plain frame", "drag plain node": "Drag a plain node", "drag nest": "Drag a nest",
         "fish parm (speed)": "Change a fish parm", "nest parm (speed_scale)": "Change a nest parm",
         "Call Home": "Call Home", "create node": "Create a node", "undo a move": "Undo a move"}
got = collections.defaultdict(list)
lines = [l for name in sys.argv[1:] for l in open(name, encoding="utf-8", errors="replace")]
for line in lines:
    m = re.match(r"(v\d\w*) \[[\d ]+\] N=(\d+)\s+(.*)", line.strip())
    if not m:
        continue
    vid, fish, rest = m.groups()
    for part in rest.split(" | "):
        mm = re.match(r"(.+?) ([\d.]+)(?: ms| \()", part.strip() + " (")
        if mm and mm.group(1) in NAMES:
            got[(vid, fish, NAMES[mm.group(1)])].append(float(mm.group(2)))
with open(HERE / "speed.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["id", "fish", "action", "ms", "rounds"])
    for (vid, fish, action), v in sorted(got.items(), key=lambda kv: (kv[0][0], int(kv[0][1]), list(NAMES.values()).index(kv[0][2]))):
        w.writerow([vid, fish, action, round(sum(v) / len(v), 2), len(v)])
print(len(got), "cells")
