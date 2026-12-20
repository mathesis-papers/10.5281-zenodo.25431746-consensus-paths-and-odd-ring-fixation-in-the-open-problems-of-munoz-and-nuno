# Consensus paths and odd-ring fixation in the open problems of Muñoz and Nuño

**Authors:** Haobo Ma, Wenlin Zhang

We solve open problems (i) and (ii) of Muñoz and Nuño (arXiv:2611.39857v1, §9, p. 12) by sweeping domain walls at p=1 and tracking an interval at r=1. For 0<r<1, every nonfrozen configuration at p=1 reaches consensus within 4L−11 positive steps on rings of length L≥3. Exactly four frozen states recur if 4 divides L, and otherwise the chain is irreducible. We determine when the relaxation time diverges as p approaches one. For odd L at r=1 and 0<p<1 we prove their fixation formula (11) and extend it to all intervals in stride-two order.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25431747](https://doi.org/10.5281/zenodo.25431747)
- Concept DOI: [https://doi.org/10.5281/zenodo.25431746](https://doi.org/10.5281/zenodo.25431746)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [munoz-nuno-2026-p1-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/munoz-nuno-2026-p1-recurrence?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Consensus paths and odd-ring fixation in the open problems of Muñoz and Nuño. Mathesis, version 2. https://doi.org/10.5281/zenodo.25431747

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Theorem (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |
| Corollary (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f9d30933d1729f7a3a17ab1fce630b1080bdde28/D5/S3/StatisticalMechanics/CellularAutomata/MunozNunoEdgeRecurrence.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
