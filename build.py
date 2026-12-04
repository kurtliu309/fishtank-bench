"""Embed the CSVs into page.html -> index.html (the GitHub Pages page).

    py build.py
"""
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).parent


def rows(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


data = {k: rows(k + ".csv") for k in ("versions", "speed", "code", "hitches")}
page = (HERE / "page.html").read_text(encoding="utf-8")
text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", r"<\/")
(HERE / "index.html").write_text(page.replace("/*DATA*/", text), encoding="utf-8", newline="\n")
print("index.html:", ", ".join("%d %s" % (len(v), k) for k, v in data.items()))
