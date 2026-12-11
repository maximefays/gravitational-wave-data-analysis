---
id: RMT-SHRINK-ORACLE-001
title: Loss-specific covariance and precision oracles
domain: cross-disciplinary
status: source-reviewed
summary: Derive two different optimal diagonal shrinkers in a fixed sample eigenbasis
  and locate when they coincide under inversion.
aliases:
- rotation-equivariant covariance
- precision shrinkage
- Frobenius oracle
prerequisites:
- PROB-ADAPT-001
related_concepts:
- RMT-SHRINK-SPECTRUM-001
- STAT-KELLY-001
sources:
- PAPER-LEDOIT-NONLINEAR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Loss-specific covariance and precision oracles

Let \(S=U\Lambda U^T\) in real dimension \(p\), with orthonormal columns \(u_i\). Freeze the eigenbasis and approximate a positive definite population covariance \(C\) by \(UDU^T\), diagonal \(D\). Orthogonal invariance converts squared Frobenius loss into \(\sum_i(d_i-u_i^TCu_i)^2+\sum_{i\ne j}|u_i^TCu_j|^2\). The exact oracle is \(d_i=u_i^TCu_i\). For a precision target, \(a_i=u_i^TC^{-1}u_i\) by the same calculation. These are inaccessible targets because \(C\) is unknown. For repeated sample eigenvalues, full rotation equivariance requires a common fitted coefficient across the degenerate block; the constrained oracle there is the average diagonal target. [Ledoit and Wolf, §3.1–3.2, Eqs. 3.3,3.6.]

The Cauchy inequality applied to \(C^{1/2}u_i\) and \(C^{-1/2}u_i\) gives \(a_id_i\ge1\), with equality exactly when \(Cu_i\) is parallel to \(u_i\). For \(C=\mathrm{diag}(1,9)\), \(u=(1,1)^T/\sqrt2\), the directional covariance is 5, inverse covariance approximation from its reciprocal is 0.2, and the directional precision is \(5/9\). The latter two have inverse-variance units. This is a finite-dimensional algebraic discrepancy before any noisy estimation of the shrinkage law.

For fixed template \(h\) and independent Gaussian test covariance \(C\), a score built from symmetric positive \(M\) has squared matched noncentrality \((h^TMh)^2/(h^TMCMh)\) at unit signal amplitude. Replacing \(M\) by any positive scalar multiple leaves this expression invariant, whereas precision Frobenius error changes. An estimator minimizing a matrix loss therefore supplies neither a power ordering across all templates nor the distribution of a search over them. Detector-dependent performance requires the signal set, the training protocol and the evaluation threshold.

[Inspected publication](https://arxiv.org/abs/1207.5322v1)
