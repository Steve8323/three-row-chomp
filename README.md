# Three-row Chomp

A linear search cutoff for termination and bounds on the periods of surviving rows.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [When losing positions disappear in three-row Chomp](chomp/paper.md)

For a bottom row of length r, a search through middle length ⌊(5r + 4)/3⌋ decides whether losing positions continue forever.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/chomp) · [PDF](chomp/paper.pdf) · [Source](chomp/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd chomp && cd source && python3 -BS check.py && python3 -BS stale.py)
```

These are AI-assisted research preprints with internal checks. The papers identify earlier work and state the scope of the contributions. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Individual papers give the exact requirements. Commands above test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
