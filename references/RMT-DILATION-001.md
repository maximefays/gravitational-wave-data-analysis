---
id: RMT-DILATION-001
title: Concentration of a rectangular cross-channel response
domain: cross-disciplinary
status: source-reviewed
summary: Use self-adjoint dilation to keep the input-side and output-side variance
  contributions when bounding a non-square operator.
aliases:
- Hermitian dilation
- rectangular matrix Bernstein
- cross covariance concentration
prerequisites:
- RMT-BERNSTEIN-001
related_concepts:
- RMT-GRAM-GAP-001
- NOISE-WIENER-001
sources:
- PAPER-TROPP-TAILS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Concentration of a rectangular cross-channel response

Suppose a rectangular \(d_1\times d_2\) error matrix is the sum of independent, zero-mean \(Z_i\) of operator norm at most \(R\). Each cross term may arise from the outer product of a strain-feature vector and a witness-feature vector **within the same block**; independence is required across blocks. A rectangular matrix has no ordered real eigenvalues. Embed it as
\[
H(Z)=\begin{pmatrix}0&Z\\ Z^H&0\end{pmatrix}.
\]
Squaring gives diagonal blocks \(ZZ^H\) and \(Z^HZ\). Each singular triplet supplies paired eigenvalues \(\pm\sigma\). In particular \(\lambda_{\max}(H(\sum Z_i))=\|\sum Z_i\|_{\rm op}\). One application of the one-sided matrix Bernstein theorem therefore gives a prefactor \(d_1+d_2\), with variance parameter
\[
v=\max\{\|\textstyle\sum E Z_i Z_i^H\|_{\rm op},\|\textstyle\sum E Z_i^H Z_i\|_{\rm op}\}.
\]
The exponent is \(-t^2/[2(v+Rt/3)]\). The Hermitian notation agrees with a covariance orientation \(E[z_{\rm strain}z_{\rm witness}^H]\). [Tropp, §2.6 and Theorem 1.6](https://arxiv.org/abs/1004.4389v7)

Why both sides? For \(Z_i=\varepsilon_i e_1 e_i^T\), independent random signs and distinct witness directions, \(\sum E Z_i^T Z_i=I\) but \(\sum E Z_i Z_i^T=n e_1e_1^T\). The measured error is a single row of \(n\) signs with deterministic norm \(\sqrt n\). Keeping only the input-side factor would suggest a variance scale of one. Scaling by the sampling count yields the corresponding mean-estimation inequality. This is a geometric statement about all witness combinations simultaneously.

Determine whether the target is a cross-covariance, gain or coherence. A cross-spectrum concentration bound has units of the product of channel units and must be propagated through separate witness covariance inversion before citing it as a transfer-function error. If whiteners or sensor sets were learned from the same blocks, conditioning on them as fixed usually breaks the stated independent-summand model. A complex phase error can cause subtraction despite small elementwise amplitude changes; the operator metric is informative only once the intended units and input norm have been fixed.

[Inspected source edition](https://arxiv.org/abs/1004.4389v7)
