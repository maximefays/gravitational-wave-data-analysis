---
id: RMT-CHERNOFF-001
title: Random sensor coverage and matrix Chernoff bounds
domain: cross-disciplinary
status: source-reviewed
summary: Check whether bounded independent information contributions cover every direction
  before estimating a network parameter.
aliases:
- matrix Chernoff
- random information matrix
- lower tail
- experimental design
prerequisites:
- RMT-BERNSTEIN-001
related_concepts:
- RMT-GAP-001
- NET-RANK-001
sources:
- PAPER-TROPP-TAILS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Random sensor coverage and matrix Chernoff bounds

Let each independently sampled measurement block contribute an information matrix \(X_i\succeq0\), with \(\lambda_{\max}(X_i)\le R\). For \(H=\sum_iX_i\), \(\mu_-=\lambda_{\min}(EH)>0\) and \(0<\delta<1\), the lower-tail estimate is
\[
\Pr\{\lambda_{\min}(H)\le (1-\delta)\mu_-\}
\le d\left[\frac{e^{-\delta}}{(1-\delta)^{1-\delta}}\right]^{\mu_-/R}.
\]
It follows from the one-sided concentration argument with a negative exponential tilt. The exponent is dimensionless. \(\mu_-\) depends on the weakest **common** parameter direction, so the trace or the sum of single-block minima gives an inadequate description of complementary measurements. [Tropp, Theorem 1.1 and Corollary 5.2](https://arxiv.org/abs/1004.4389v7)

For an elementary example, take iid blocks \(e_1e_1^T\) or \(e_2e_2^T\) with equal probabilities in dimension two. Every block has rank one and zero minimum eigenvalue, yet \(EH=(n/2)I\). The sum has zero minimum eigenvalue exactly if all draws measure the same axis, with probability \(2^{1-n}\) for \(n\ge1\). This verifies that complementarity can create rank while the expectation alone does not ensure rank in a given realization. Deterministic repeated measurements along just one direction have \(\mu_-=0\) and the displayed positive-gap certificate does not apply.

For a response row \(b_i^H\) and independent unit-variance noise, the matrix \(b_i b_i^H\) enters the fixed-design normal equations. Random observing schedules or independently selected sensors can generate a random design ensemble. Within a particular realized schedule evaluate its actual singular spectrum. A lower information bound controls possible inversion error conditional on an appropriate noise model; it does not identify a source class without an associated hypothesis. Long stretches of common detector downtime violate independence across samples. Use the actual block-level design or a dependence-aware argument rather than interpreting repeated equal response rows as independent trials.

[Inspected source edition](https://arxiv.org/abs/1004.4389v7)
