---
id: BURST-CLUSTEREXCESS-001
title: Conditional excess power of a threshold-selected component
domain: burst-searches
status: source-reviewed
summary: Distinguish summed excess above a tile threshold from summed raw tile power
  and identify which selection preserves a Gamma law.
aliases:
- selective cluster power
- exponential overshoot
- TFCLUSTERS energy veto
prerequisites:
- BURST-PERCOLATION-001
related_concepts:
- BURST-POWER-001
- BURST-HYSTERESIS-001
sources:
- PAPER-SYLVESTRE-TFCLUSTERS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Conditional excess power of a threshold-selected component

Let independent powers Pᵢ be exponential with mean ε². Define black by Pᵢ>η, and condition on a given connected black component of S sites including its white outer boundary. For any one of the selected sites, Pr(Pᵢ−η>x | Pᵢ>η)=exp(−x/ε²) for x≥0 by tail division. Its excesses are conditionally independent since component membership uses just threshold indicators. Consequently Q_ex=∑(Pᵢ−η) has a Gamma distribution with shape S and scale ε². Its survival at q≥0 is exp(−q/ε²) times the sum over k=0,…,S−1 of (q/ε²)ᵏ/k!. The raw total Q_raw=∑Pᵢ is shifted right by Sη. Changing units multiplies η, ε² and q by the same power factor. [Sylvestre, Eqs. (18)–(21)](https://arxiv.org/abs/gr-qc/0210043v1)

For S=1 and 0<q<η a raw-power survival is one but an excess-power survival lies strictly below one. This distinguishes the variables without an experiment. Eqs. (20)–(21) in the inspected preprint carry the raw-sum offset despite Eq. (18)'s excess-sum definition. Consult the dedicated failure entry before implementing a search cut. For a varying cluster size, confusing them introduces an S-dependent ranking shift.

Outside the idealization, conditioning on a high seed inside a lower-threshold cluster inspects a second bit of each amplitude; conditional excesses no longer all share this simple unconditioned exponential law. Choosing the most energetic candidate at fixed size changes its tail too. If a candidate is selected by a deterministic shape rule using only all binary marks, one can still apply the conditional Gamma law at fixed size with iid exponential pixels. Real-valued single-quadrature coefficients, correlations, uncertain whitening and extra amplitude-dependent choices each need a different argument.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0210043v1)

## Analysis workflows

- [Short-duration all-sky burst search and candidate review](methodology/BURST-SHORT.md)
