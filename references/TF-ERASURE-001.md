---
id: TF-ERASURE-001
title: Which lost time-frequency coefficients destroy an inverse?
domain: signal-processing
status: source-reviewed
summary: A missing atom changes the frame operator by a rank-one term. Its leverage
  determines exact recoverability after one erasure.
aliases:
- frame erasures
- leverage score
- missing tiles
- Naimark projection
prerequisites:
- TF-DUAL-001
related_concepts:
- TF-ATOMS-001
- RMT-ANGLES-001
sources:
- PAPER-MORGENSHTERN-FRAMES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Which lost time-frequency coefficients destroy an inverse?

Suppose a fixed observed channel with analysis matrix \(T\) loses a known list of coefficients, while retaining the other complex coefficients exactly. Start from full column rank and write \(S=T^HT\). Removing row \(g_j^H\) changes the normal matrix to \(S'=S-g_jg_j^H\). In normalized coordinates \(S'=S^{1/2}(I-vv^H)S^{1/2}\), \(v=S^{-1/2}g_j\). Hence invertibility survives exactly when \(\ell_j=g_j^HS^{-1}g_j<1\). This finite-dimensional result follows by congruence and reproduces the completeness criterion involving an atom and its canonical dual. [Morgenshtern and Bölcskei, Theorem 3.29](https://arxiv.org/abs/1104.4300v1)

Because \(\ell_j=(TT^\dagger)_{jj}\), \(0\le\ell_j\le1\) and \(\sum_j\ell_j=n\) for \(n\) input coordinates. The average \(n/m\) does not certify one particular pixel. The post-erasure lower bound obeys \(\lambda_{\min}(S')\ge(1-\ell_j)\lambda_{\min}(S)\). For a unit Parseval frame this is exact if \(g_j\ne0\). For erasure set \(J\), the analogous criterion is \(\|T_JS^{-1/2}\|_{\rm op}<1\), obtained by subtracting \(T_J^HT_J\). Two rows that duplicate the only measurement of one coordinate each have leverage \(1/2\) after normalization. Removing both destroys that coordinate even when all other frequencies are perfectly covered.

For a fixed mask, compute the smallest retained singular value and, if using a likelihood, propagate the retained noise covariance on its range. A missing-bin reconstruction with strong regularization can have a small variance while its response to a lost mode is zero. Masks triggered by unusually large pixel values additionally transmit censoring information. Conditioning on such a mask as though exogenous changes the likelihood; calibration must replay its trigger. The frame bound is a stability statement for linear coordinates. It supplies neither a mask probability nor a sky-search background.

[Inspected source edition](https://arxiv.org/abs/1104.4300v1)
