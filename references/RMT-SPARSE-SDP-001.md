---
id: RMT-SPARSE-SDP-001
title: A convex upper bound for sparse eigenvalue detection
domain: cross-disciplinary
status: source-reviewed
summary: Lift a sparse direction into a positive semidefinite matrix and determine
  which detection thresholds survive the relaxation.
aliases:
- semidefinite relaxation
- sparse PCA optimization
- entrywise matrix norm
prerequisites:
- RMT-SPARSE-PCA-001
related_concepts:
- INV-FACTORS-001
- RMT-ANGLES-001
sources:
- PAPER-BERTHET-SPCA
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# A convex upper bound for sparse eigenvalue detection

For unit \(u\) supported on at most \(k\) coordinates, \(Z=uu^T\) is positive semidefinite, has unit trace, and satisfies \(\sum_{ij}|Z_{ij}|=\|u\|_1^2\le k\). Dropping both the rank-one condition and the exact support yields
\[
D_k(S)=\max_{Z\succeq0,\ \mathrm{tr}Z=1,\ \sum_{ij}|Z_{ij}|\le k}\mathrm{tr}(SZ).
\]
The entrywise norm here differs from the induced matrix 1-norm. The rank-constrained directions are a subset of this feasible set, giving \(T_k(S)\le D_k(S)\le\lambda_{\max}(S)\) for any symmetric \(S\). The upper bound follows by decomposing \(Z\) into an eigenbasis with nonnegative weights summing to one. [Berthet and Rigollet, §6, Eqs. (6.1)–(6.2)](https://arxiv.org/abs/1202.5070v3)

The extremes are informative. At \(k=1\), nonnegative diagonal entries already sum to one, so no off-diagonal entries can remain and \(D_1=\max_i S_{ii}\). At \(k=p\), every unit vector obeys the sparsity surrogate and \(D_p=\lambda_{\max}(S)\). For intermediate \(k\) the optimizer can mix several directions. A large value of the relaxation certifies an upper bound is large and does not by itself exhibit a feasible \(k\)-sparse waveform. Conversely, an upper bound below threshold rules out every such empirical Rayleigh quotient.

As a test, a large \(D_k\) can be independently calibrated. The deterministic inequality permits applying an upper null bound for \(D_k\) to \(T_k\), and a lower power bound for \(T_k\) to \(D_k\) at the **same numerical threshold**. It does not transfer a threshold calibrated for \(T_k\) to the relaxed test at the same false alarm probability. The source analyzes statistical separations for particular efficiently computable statistics; hardness conclusions depend on a reduction and a computational conjecture. For short detector vectors, maximizing over a few supports need not be costly. The high-dimensional setting of interest is a bank of many measured features, with known covariance, independent training or an explicitly adapted calibration, and a physically motivated coordinate basis.

[Inspected source edition](https://arxiv.org/abs/1202.5070v3)
