---
id: FAIL-ADAPT-001
title: A covariance fit containing the candidate can cap its coherent gain
summary: Including the scored vector in a K-vector sample covariance bounds the rank-one gain by K and changes its finite-sample threshold.
sources: [PAPER-CIREDDU-2024, PAPER-ROBEY-1992]
related_concepts: [PROB-ADAPT-001, NET-PROJ-001]
---

At one fixed bin, fit a positive-definite covariance to three uncentered two-detector columns, then evaluate the coherent rank-one gain on one of those same columns. Whatever its measured amplitude, the gain is at most three. A cut at 4.605 intended to admit one noise trial in a hundred admits none. With an independent three-column covariance estimate the same cut admits about 23 trials in a hundred under the proper-complex Gaussian model. The same-vector bound follows from projecting a coordinate vector onto a unit row in the three-dimensional space of observations. It holds for every full-row-rank sample matrix.

Inspect the training/scoring identifiers and the divisor used for the sample covariance. A noise-only calibration must reproduce their overlap, the sample count, and any subsequent maximizations. For the inclusive design, using its own 1% threshold of 2.700 restores null calibration under the model. Holding the candidate out requires separate training data and gives a different threshold. A calibrated null probability alone does not establish detection efficiency. PROB-ADAPT-001 and VAL-ADAPT-001 derive and test this example. The cited works supply the known-covariance and independent-training detector controls. [Cireddu et al., Sec. II.A](https://arxiv.org/abs/2312.14614v3) · [Robey et al.](https://doi.org/10.1109/7.135446)
