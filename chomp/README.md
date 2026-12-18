# Three-row Chomp

Steven Hou · December 18, 2026 · Counting proof

For a bottom row of length r, a search through middle length ⌊(5r + 4)/3⌋ decides whether losing positions continue forever.

[Paper](paper.md) · [PDF](paper.pdf) · [Website](https://stevehou.com/work/game-theory/2026-12-18/chomp) · [Code and data](source/) · [Suite index](https://github.com/Steve8323/game-theory-suite)

Run the following from this directory. See the paper for dependencies, optional checks and any additional proof steps.

```sh
cd source &&
python3 -BS check.py &&
python3 -BS stale.py
```

AI-assisted research preprint. Internal verification only. See the repository license for reuse.
