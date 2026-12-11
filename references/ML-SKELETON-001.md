---
id: ML-SKELETON-001
title: Skeleton overlap for thin transient masks
domain: machine-learning
status: source-reviewed
summary: Relate a centerline-based segmentation loss to connectivity and identify
  the physical measurements it omits.
aliases:
- clDice
- centerline Dice
- soft skeleton
- topology preserving segmentation
prerequisites:
- ML-SEGMENT-001
related_concepts:
- TF-FILTRATION-001
- BURST-GRAPH-001
sources:
- PAPER-SHIT-CLDICE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Skeleton overlap for thin transient masks

For nonempty binary target \(V_L\), predicted mask \(V_P\), and their nonempty skeletons \(S_L,S_P\), topology precision is \(p=|S_P\cap V_L|/|S_P|\) and topology sensitivity is \(s=|S_L\cap V_P|/|S_L|\). The centerline Dice score is \(2ps/(p+s)\) when the denominator is positive. Foreground volume overlap scores weight pixels by area. Centerline overlap instead gives a long thin branch leverage proportional to centerline length, useful when a one-pixel gap changes connectivity. A soft surrogate approximates erosion, dilation and iterated skeletonization on soft masks. The paper combines its soft loss with a volumetric loss. [Shit et al., §§2–4 and Algorithms 1–2](https://arxiv.org/abs/2003.07311v7)

Perfect foreground clDice means two *inclusions*, \(S_P\subseteq V_L\) and \(S_L\subseteq V_P\). It does not imply equality of the masks. For two ideal concentric solid tubes of different widths with the same centerline, both scores are one. The paper's stronger homotopy statement requires specified foreground **and background** skeleton conditions and image topology hypotheses. Near-perfect differentiable training loss does not fulfill the binary inclusions. Treatment of an empty target or prediction also matters for background-only windows; smoothing a zero denominator is an evaluation convention that changes the contribution of rare empty examples.

For a strain time-frequency track, define the grid, spacing, adjacency, threshold and treatment of junctions before defining a skeleton. A path missing a small segment may split into components; a long thin instrumental line can receive an excellent score against a line-like mask. The metric discards coherent phase, absolute signal energy, uncertainty in an analyst's centerline, and noise livetime. Its use to train pixel segmentation therefore supplies no measured false-alarm rate for a track search. A detection study would need a separate frozen event ranking and noise exposure, with segmentation evaluated on the intended conditional sample.

[Inspected source edition](https://arxiv.org/abs/2003.07311v7)

## Analysis workflows

- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
