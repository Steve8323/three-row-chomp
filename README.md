# Three-row Chomp

If (q,q,r) is a loss for the player to move, then q ≤ ⌊(5r+4)/3⌋, so a finite search decides whether the losing line with bottom row r stops. The periods of surviving rows are also bounded.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [How far to search for a vanishing line in three-row Chomp](chomp/paper.md)

In three-row Chomp, a search up to q = ⌊(5r+4)/3⌋ decides whether the losing positions with bottom row r ever stop.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/chomp) · [PDF](chomp/paper.pdf) · [Source](chomp/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd chomp && cd source && python3 -BS check.py && python3 -BS stale.py)
```

## Status

These are AI-assisted research preprints with internal checks. Each paper identifies earlier work and states the scope of its contribution. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Each paper gives its exact requirements. The commands given for each paper test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
