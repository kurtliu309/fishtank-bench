"""Embed the four CSVs into page.html -> index.html (the GitHub Pages page).

    py build.py
"""
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).parent


def rows(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


data = {"code": rows("code_metrics.csv"), "live": rows("live_old_vs_new.csv"),
        "stages": rows("stage_frames.csv"), "baselines": rows("baselines.csv")}
page = (HERE / "page.html").read_text(encoding="utf-8")
text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
(HERE / "index.html").write_text(page.replace("/*DATA*/", text), encoding="utf-8", newline="\n")
print("index.html:", len(data["code"]), "code rows,", len(data["live"]), "live rows,",
      len(data["stages"]), "stage rows,", len(data["baselines"]), "baseline rows")
