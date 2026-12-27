# AI Research Trajectory

This repository contains the solution package for OpenPhysics Commons problem **PC-13635** (*Realizability of finite-range pair correlations of lattice gases in dimension two and higher*), produced with assistance from the **GPT-6 series** models under human supervision by Bo Chen (University of Hong Kong).

## Summary of Workflow

1. **Binary Wang-tile reduction (`ORDINARY.md`, `DECAY.md`)**: Constructed exact rational frequency-canceling mixtures encoding Wang tiling constraints into binary finite-range pair correlations in $d \ge 2$, adding tile copies to capture same-type exclusions and extending the reduction to asymptotic pair-correlation decay.
2. **Promise and fixed-radius extensions (`PROMISE.md`, `ALL_RADII.md`)**: Established undecidability of pair decay even under the promise of an ordinary periodic realization, and extended all results to every sufficiently large fixed radius $R$.
3. **Verification & packaging (`scripts/*.py`)**: Verified all finite pair-table identities in exact rational arithmetic across Python 3.9 and 3.15, compiled `paper.pdf` with stripped metadata, and sanitized `trace/session_trace.jsonl` (33 events).
