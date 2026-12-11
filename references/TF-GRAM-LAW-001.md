---
id: TF-GRAM-LAW-001
title: The null law of energy in a fixed redundant tile
domain: signal-processing
status: source-reviewed
summary: Find the independent Gaussian coordinates behind tile power using the spectrum
  of the weighted atom Gram matrix.
aliases:
- weighted exponential sum
- effective degrees of freedom
- redundant pixel energy
prerequisites:
- TF-ATOMS-001
- STAT-GAUSS-001
related_concepts:
- BURST-POWER-001
- TF-DUAL-001
sources:
- PAPER-MORGENSHTERN-FRAMES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# The null law of energy in a fixed redundant tile

Let \(x\sim\mathcal{CN}(0,I_n)\) be proper complex whitened coordinates and \(c=Tx\in\mathbb C^m\) complex analysis coefficients on a fixed tile. A fixed positive semidefinite weight \(W\) gives \(E=c^HWc=x^HBx,\ B=T^HWT\). All normalization, including per-pixel variances, belongs in \(T,W\). Diagonalizing \(B\) by a unitary similarity gives \(E\stackrel d=\sum_{i=1}^{r}\lambda_i Z_i\), with positive eigenvalues \(\lambda_i\) and independent unit-mean exponentials. Its Laplace transform is \(\prod_i(1+t\lambda_i)^{-1}\). The frame geometry comes from the source's Theorems 3.9 and 3.20. The statistical law here follows independently from isotropy of the proper complex normal.

Thus the mean is \(\operatorname{tr}B\), the variance is \(\operatorname{tr}B^2\). Their ratio gives a moment-equivalent gamma shape \(r_{\rm eff}=(\operatorname{tr}B)^2/\operatorname{tr}(B^2)\le r\), for positive total weight. Matching moments does not match the tail. For instance eigenvalues \(2,1\) give survival \(2e^{-u/2}-e^{-u}\) for \(u\ge0\), by convolution. A gamma fit of shape \(9/5\) and scale \(5/3\) has a different exponential decay. Equal positive eigenvalues yield the exact gamma law, including a tight frame on a subspace. Real unit Gaussians instead contribute independent \(\chi^2_1\) variables with variance multiplier two. For improper coefficients formed from real strain, work in the underlying real quadratures.

If the goal is invariant excess power in the entire measured row space, use \(W=(TT^H)^\dagger\): the resulting \(B\) is a projector. Two proportional rows then carry one complex degree of freedom. If intensity weighting is deliberate, retain the eigenvalues and calibrate the chosen score. For mean signal \(s\), the mean energy increment is \(s^HBs\), which depends on orientation even for equal strain norm. Re-estimated whitening, data-selected tiles or a maximum over \(T\) require their own sampling model. Increasing the number of correlated pixels can give a stable-looking mean energy while leaving extreme-tail sensitivity to the largest eigenvalue.

[Inspected source edition](https://arxiv.org/abs/1104.4300v1)
