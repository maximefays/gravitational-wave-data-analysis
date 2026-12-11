---
id: RMT-SPECTRAL-ROBUST-001
title: Robust matrix means by spectral truncation
domain: cross-disciplinary
status: source-reviewed
summary: Estimate a Hermitian mean under finite second matrix moment and identify
  the fourth-moment cost for covariance estimation.
aliases:
- spectral truncation
- matrix Catoni estimator
- heavy-tailed covariance
- matrix mean
prerequisites:
- RMT-BERNSTEIN-001
related_concepts:
- PROB-SCATTER-001
- RMT-PAIR-COV-001
sources:
- PAPER-MINSKER-MATRIX
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Robust matrix means by spectral truncation

For iid Hermitian \(Y_i\) of size \(d\), take a nondecreasing scalar function satisfying
\[
-\log(1-u+u^2/2)\le\psi(u)\le\log(1+u+u^2/2).
\]
Apply \(\psi\) to eigenvalues, preserving eigenvectors. One allowed choice is \(\operatorname{sign}(u)\log(1+|u|+u^2/2)\). The estimator is \(\widehat M=(n\theta)^{-1}\sum_i\psi(\theta Y_i)\). Given a proxy \(\sigma^2\ge\|E Y^2\|_{\rm op}\), choose \(\theta=\sqrt{2t/n}/\sigma\). Theorem 3.1 implies
\[
\Pr\{\|\widehat M-EY\|_{\rm op}\ge\sigma\sqrt{2t/n}\}\le2d e^{-t}.
\]
This choice optimizes the source's exponential bound for the stated target confidence. The uncentered second moment enters this simple version. Increasing confidence changes the estimator. This is a finite-sample sampling guarantee under a specified moment model. [Minsker, Theorem 3.1 and §4.1](https://arxiv.org/abs/1605.07129v5)

For known zero-mean strain features use \(Y=zz^H\). Then \(Y^2=\|z\|^2zz^H\), so finite feature variance alone is insufficient for the quoted bound. By diagonalizing this rank-one matrix the contribution for nonzero \(z\) equals \(zz^H\,\psi(\theta\|z\|^2)/(\theta\|z\|^2)\); a zero vector contributes zero. Thus attenuation depends on norm in the chosen coordinates. For the displayed odd monotone choice, the resulting matrix is positive semidefinite. Since \(\theta\|z\|^2\) must be dimensionless, \(\theta\) has reciprocal covariance units. Arbitrary rescaling of individual channels can change radial weighting and inferred directions. A single scale factor can instead be absorbed by retuning \(\theta\).

With finite moments but very few observed directions the estimator may remain singular. A confidence bound on \(\widehat M\) controls a precision matrix only conditional on a separate positive lower spectral bound. Distinguish stochastic heavy tails from adversarially replaced examples. The theorem supplies neither a distribution-free replacement breakdown point nor a calibrated detector using a covariance estimate inclusive of the candidate. A robust fit that attenuates coherent candidates during training can change both signal efficiency and false-alarm probability.

[Inspected source edition](https://arxiv.org/abs/1605.07129v5)
