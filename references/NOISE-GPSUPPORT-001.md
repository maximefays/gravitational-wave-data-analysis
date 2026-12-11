---
id: NOISE-GPSUPPORT-001
title: The spatial prior and its native interpolation space
domain: noise-subtraction
status: analytically reviewed
summary: Determine whether a deterministic smoothness guarantee covers a typical draw
  from the Gaussian field used to design the sensors.
aliases:
- Karhunen–Loève expansion
- Gaussian process sample paths
- model support
- Cameron-Martin space
prerequisites:
- NOISE-POWERFUNCTION-001
related_concepts:
- NOISE-KERNELRIDGE-001
sources:
- PAPER-KANAGAWA-KERNEL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# The spatial prior and its native interpolation space

Suppose a real field has a continuous positive covariance kernel on a compact domain with finite reference measure, and a trace-class Mercer expansion with infinitely many nonzero eigenvalues λ_j and normalized eigenfunctions φ_j. A centered Gaussian field admits coefficients sqrt(λ_j)Z_j with independent real standard Gaussian Z_j in the corresponding mean-square representation. The native RKHS has squared norm Σ a_j²/λ_j for an expansion with coefficients a_j. Substitution of GP coefficients into the partial sums gives Σ Z_j², diverging almost surely by the strong law. Under these assumptions a GP realization lies outside its own RKHS with probability one even though its posterior mean with finite data lies in the span of kernel representers. Vanishing λ_j make the high modes contribute little integrated field energy without controlling that native norm.

At fixed finite rank r the same calculation yields a chi-square variable with r degrees of freedom. That distinction matters when a spatial field model is a truncated seismic mode bank: a chosen radius B can contain a specified prior probability by an explicitly dimension-dependent quantile. In the infinite-dimensional setting a larger function space or a different norm can have finite typical radius. The sampled covariance fit cannot diagnose this from a handful of equally spaced witnesses.

A bound for every field in a unit native-space ball and a posterior RMS under the GP can represent the same functional variance through duality, as described in NOISE-POWERFUNCTION-001. Claiming the first bound as a probability-one bound on the actual field would exchange quantifiers. A support assumption for underground motion should specify both the spatial prior and the deterministic perturbations admitted around it. Kanagawa et al. v3, Theorems 3.5, 3.8 and 3.11 and surrounding same-kernel discussion. The truncated chi-square check is independent. [Inspected manuscript](https://arxiv.org/abs/2506.17366v3)
