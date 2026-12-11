---
id: INV-STABLE-PCP-001
title: Dense perturbations in principal component pursuit
domain: cross-disciplinary
status: source-reviewed
summary: Separate assumptions on rank incoherence, sparse support and dense noise
  radius when applying a matrix decomposition to detector transients.
aliases:
- stable principal component pursuit
- noisy robust PCA
- structured corruption
- dense perturbations
prerequisites:
- INV-FACTORS-001
related_concepts:
- RMT-GAP-001
- NET-RANK-001
sources:
- PAPER-ZHOU-STABLE-PCP
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Dense perturbations in principal component pursuit

Let \(M=L_0+S_0+Z_0\) be a real \(n\times n\) measurement matrix, with low-rank \(L_0\), entry-sparse \(S_0\), and \(\|Z_0\|_F\le\delta\). Minimize \(\|L\|_*+n^{-1/2}\|S\|_1\) subject to \(\|M-L-S\|_F\le\delta\). Here \(\|\cdot\|_1\) sums absolute entries and \(\|\cdot\|_*\) sums singular values. Both terms have the entry amplitude unit. A Frobenius noise radius has that same unit but aggregates all entries. For independent noise of variance \(\sigma^2\) per real entry, \(E\|Z_0\|_F^2=n^2\sigma^2\); a single-sample RMS is the wrong radius. A Gaussian norm quantile requires its assumed covariance. The theorem itself allows arbitrary dense noise within the radius. [Zhou et al., arXiv v1, Eqs. (2)–(6), Theorem 2](https://arxiv.org/abs/1001.2363v1)

With \(\mu\)-incoherent singular spaces as in Eq. (2), sufficiently small constants, rank at most \(\rho_r n/(\mu\log^2n)\), and a uniformly selected support of size at most \(\rho_s n^2\), the squared error sum for \(L,S\) is bounded by \(C n^2\delta^2\) with high probability over **support location**. Large sparse-entry amplitudes are allowed. The source proof uses tangent-space versus support-space separation and a dual certificate. Feasibility alone bounds \(\|(\widehat L-L_0)+(\widehat S-S_0)\|_F\le2\delta\); cancellation prevents this elementary bound from controlling either error separately. At \(\delta=0\) the theorem recovers both true matrices under its hypotheses. The dimension multiplier grows in the stated noisy bound. For rectangular \(n_1\times n_2\) matrices §VI uses the factor \(n_1n_2\) in the squared bound, smaller dimension for the rank numerator, and the larger dimension for the logarithm and weight.

A persistent disturbance localized at one detector occupies an entire row. A short coherent waveform over one sample window can occupy one column. Both patterns are rank one and each can be sparse in a large time-feature array; neither has the uniform support law above. A fixed detector count of two or three with arbitrarily long observation time does not satisfy a growing balanced-matrix argument for free. Whitening across detectors can spread a detector-local outlier spatially, changing the support before the algorithm ever sees it. Establish the axes and their null covariance, estimate what astrophysical responses look like on those axes, and justify the noise radius before fitting. Residual bounds on recovery give no distribution for the largest candidate built from a fitted component. Search calibration needs the full fit and ranking rule.

[Inspected source edition](https://arxiv.org/abs/1001.2363v1)
