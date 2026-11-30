# Fishtank Benchmarks

Interactive benchmark page for Fishtank, a Houdini toy that turns network nodes into pet fish: code size, complexity and frame time across three refactors, and the old code against the rewrite run back to back in the same Houdini.

Page: https://kurtliu309.github.io/fishtank-bench/

- `page.html` is the page template; `py build.py` embeds the three CSVs into `index.html`.
- `make_stages.py` turns the stage bench output into `stage_frames.csv`.
