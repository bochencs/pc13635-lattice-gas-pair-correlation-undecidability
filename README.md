# PC-13635: Undecidability of Finite-Range Pair-Correlation Realizability for Binary Lattice Gases in Dimensions $d \ge 2$

Complete resolution of **PC-13635** (*Realizability of finite-range pair correlations of lattice gases in dimension two and higher*).

## Main Results

For every fixed dimension $d \ge 2$, every rational density $0 < \rho < 1$, and every sufficiently large fixed range $R$, we prove algorithmic undecidability of finite-range rational binary pair-correlation realizability across all three variants:

1. **Ordinary translation-invariant realizability (`ORDINARY.md`, Part I of `paper.pdf`)**: Encodes Wang tiling problems into rational finite-range binary pair-correlation tables $(\rho, g(r))_{0 < |r| \le R}$, eliminating unknown tile frequencies via exact mixture cancellation and reducing multi-symbol tiles to one binary occupation variable per lattice site.
2. **Realizability with asymptotic pair decay (`DECAY.md`, Part II of `paper.pdf`)**: Proves that requiring $P(\eta_x = 1, \eta_{x+r} = 1) \to \rho^2$ as $|r| \to \infty$ remains undecidable in every $d \ge 2$.
3. **Pair-decay realizability under a periodic-realization promise (`PROMISE.md`, Part III of `paper.pdf`)**: Proves that even when an ordinary periodic realization is promised to exist, deciding whether a pair-decaying realization exists is undecidable.
4. **All sufficiently large fixed radii (`ALL_RADII.md`, Part IV of `paper.pdf`)**: Extends undecidability to every fixed radius $R$ above an explicit threshold (without contradicting small-radius decidable regimes).
5. **Exact rational verification (`scripts/check.py`, `scripts/check_promise.py`, `scripts/check_fixed.py`, `scripts/check_windows.py`)**: Verifies all binary tile-encoding pair tables, orientation/exclusion recoveries, promised-law rational identities, and 3D window/walk tables using only the Python 3 standard library.

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript (16 pages).
- `ORDINARY.md`, `DECAY.md`, `PROMISE.md`, `ALL_RADII.md` — Complete mathematical proofs.
- `scripts/check.py`, `scripts/check_promise.py`, `scripts/check_fixed.py`, `scripts/check_windows.py` — Standalone standard-library Python 3.9+ exact verifiers.
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Sanitized research trajectory and session trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Reproduction

```bash
python3 -I -B -W error scripts/check.py
PYTHONPATH=scripts python3 -B -W error scripts/check_promise.py
python3 -I -B -W error scripts/check_fixed.py
python3 -I -B -W error scripts/check_windows.py
shasum -a 256 -c SHA256SUMS
```
