---
id: RMT-RANGE-001
title: Randomized range approximation and loss of coherent signal
domain: cross-disciplinary
status: source-reviewed
summary: Translate a matrix approximation error into lost signal energy for a specified
  family of input amplitudes.
aliases:
- randomized SVD
- range finder
- Gaussian sketch
- oversampling
- subspace iteration
prerequisites:
- RMT-ANGLES-001
related_concepts:
- RMT-PROBE-001
- INV-REG-001
sources:
- PAPER-HALKO-RANGE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Randomized range approximation and loss of coherent signal

For a fixed real \(m\times n\) response or template matrix \(A\), draw \(\Omega\in\mathbb R^{n\times(k+p)}\) with independent standard normal entries. Form \(Y=A\Omega\) and an orthonormal basis \(Q\) for its range. Compression by \(Q^T\) keeps the projected family \(QQ^TA\). With \(k,p\ge2,\ k+p\le\min(m,n)\), the expected Frobenius residual is bounded by
\[
E_\Omega\|(I-QQ^T)A\|_F
\le\sqrt{1+k/(p-1)}\;\Big(\sum_{j>k}\sigma_j^2\Big)^{1/2}.
\]
The expectation varies the sketch with the matrix held fixed. This is a rank-\((k+p)\) range approximation compared with the best rank-\(k\) tail. Any further truncation inside that space adds error. [Halko, Martinsson and Tropp, Algorithm 4.1 and Theorem 10.5](https://arxiv.org/abs/0909.4061v2)

For whitened real Gaussian data of covariance \(I\) and signal \(s=Ah\), the best matched squared SNR retained after compression is \(\|Q^Ts\|^2\). The lost noncentrality equals \(\|(I-QQ^T)Ah\|^2\), bounded by the squared operator residual times \(\|h\|^2\). This follows by orthogonal decomposition and requires an actual orthonormal \(Q\). A small *relative Frobenius* residual can coexist with complete loss of a source class. For \(A=\mathrm{diag}(M,1)\) retaining just the leading direction gives relative Frobenius error \(1/\sqrt{M^2+1}\) and zero retained SNR for the second family. White noise stays white in the compressed coordinates if \(Q\) was chosen independently of them. An inferred \(Q\) based on the same candidate selects directions for large observed amplitudes.

A subspace iteration samples \((AA^T)^qA\Omega\); singular values become \(\sigma_i^{2q+1}\) before orthogonalization. It can discriminate adjacent singular values with ratio below one more sharply, at the price of further suppressing weak directions and raising conditioning demands. Normalize intermediate bases before further multiplication. Report the operator or population-weighted loss that matters for the scientific claim, and whether a frozen sketch or repeated independent sketches define the experiment. No claim about runtime or increase in search reach follows from this approximation bound.

[Inspected source edition](https://arxiv.org/abs/0909.4061v2)
