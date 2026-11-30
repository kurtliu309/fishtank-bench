"""Turn the stage bench output into stage_frames.csv (rounds averaged).

    py make_stages.py <bench output file>

Lines look like "B1 r1 <commit> N=20    frame median 0.24 ms ..." (no food,
bench_seg1) or "B3 r1 <commit> N=20    med 0.81 ms ..." (100 food nodes,
bench_seg3).
"""
import collections
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
STAGES = [("9d2d84c", "2a: refresh from events"), ("0fa1b84", "2b: nests / beds / leash"),
          ("36564fe", "3: eat and spit"), ("80df7bd", "4: glass boxes / drag"),
          ("8d2fe3d", "5: death / errors / follow"), ("318eab5", "Reviews and fixes"),
          ("6e6b102", "Final (after perf sweep)")]
SCENARIO = {"B1": "No food", "B3": "100 food nodes"}
got = collections.defaultdict(list)
for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
    m = re.match(r"(B[13]) r\d (\w+) N=(\d+)\s+(?:frame median|med) ([\d.]+) ms", line)
    if m:
        got[(m.group(1), m.group(2), m.group(3))].append(float(m.group(4)))
with open(HERE / "stage_frames.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["order", "stage", "commit", "scenario", "fish", "frame_ms", "rounds"])
    for i, (commit, stage) in enumerate(STAGES, 1):
        for b, scen in SCENARIO.items():
            for fish in ("20", "200", "1000"):
                v = got.get((b, commit, fish))
                if v:
                    w.writerow([i, stage, commit, scen, fish, round(sum(v) / len(v), 2), len(v)])
print(open(HERE / "stage_frames.csv", encoding="utf-8").read())
