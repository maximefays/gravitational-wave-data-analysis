---
id: FAIL-ADAPT-SHAPE-001
title: A scale-invariant filter can have a fifty-percent background at a nominal one-percent cut
summary: Unequal perturbations to primary channel variances distort the angular null even with ideal secondary training.
sources: [PAPER-KRAUT-SCHARF-1999]
related_concepts: [STAT-ACE-001, STAT-KELLY-001, PROB-SCATTER-001]
---

In two proper-complex channels with known secondary identity covariance, use the angular fraction of total energy in the first channel. It is uniform under matched primary noise, so a cut at 0.99 rejects one percent. Rescale *both* primary channels by any common nonzero factor and every observed score remains identical. Instead leave the second noise variance at one and raise the first to 99. Passing the same cut now requires the first unit exponential to exceed the second after dividing out their respective variances. It happens with probability one half. No finite-training approximation, sky scan, or dependence between channels enters this discrepancy.

Compare generalized eigenvalues of independent background covariance estimates across detector states. A pure common-scale change gives identical ratios in every direction. If relative eigenvalues or their directional alignment vary, evaluate the full selection rule within each state or model the permissible shape changes and recalibrate. Smaller state-specific training sets make inverse covariance estimation more variable. At low counts, uncertainty in an eigenvalue ratio limits any claim about tail stability. [Kraut & Scharf, Eqs. (18), (21), (26)–(27)](https://doi.org/10.1109/78.782198)
