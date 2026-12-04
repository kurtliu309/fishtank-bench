# Fishtank Benchmarks

Interactive benchmark page for Fishtank, a Houdini toy that turns network nodes into pet fish: frame time and code for every version across four refactors, all measured back to back in the same Houdini. Pick a version to highlight and compare it.

Page: https://kurtliu309.github.io/fishtank-bench/

- `versions.csv`: the seven versions (commit, names, whether it steps at most 30 fish per frame).
- `speed.csv`: frame time after each action at 20 / 200 / 1000 fish, from `make_speed.py <bench output>`.
- `code.csv`: code size and complexity per version.
- `hitches.csv`: the heavier benches that only run on the rewritten code.
- `page.html` is the template; `py build.py` embeds the CSVs into `index.html`.
