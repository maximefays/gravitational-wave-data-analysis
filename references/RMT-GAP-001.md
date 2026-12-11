---
id: RMT-GAP-001
title: Population eigengaps and perturbation of a measured noise subspace
domain: cross-disciplinary
status: source-reviewed
summary: Control eigenspace rotation by the covariance perturbation divided by the
  outside gap of a specified spectral cluster.
aliases:
- Davis–Kahan
- eigenspace perturbation
- population eigengap
- degenerate covariance modes
prerequisites:
- RMT-ANGLES-001
related_concepts:
- RMT-SPIKE-001
- RMT-GRAM-GAP-001
sources:
- PAPER-YU-DAVIS-KAHAN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Population eigengaps and perturbation of a measured noise subspace

Consider real symmetric population and fitted covariance matrices \(C,\widehat C=C+E\) of size \(p\times p\), with eigenvalues in descending order. Choose contiguous eigenvectors \(r,\ldots,s\), giving dimension \(d=s-r+1\), bases \(V,\widehat V\), and outside gap \(g=\min(\lambda_{r-1}-\lambda_r,\lambda_s-\lambda_{s+1})>0\). Omit absent neighbors at the ends of the **full** spectrum. The population-gap bound is
\[
\|\sin\Theta(\widehat V,V)\|_F\le
\frac{2\min(\sqrt d\|E\|_{\rm op},\|E\|_F)}{g}.
\]
It is deterministic in finite dimensions. Both the numerator and gap have covariance units. The constant and norm choice refer to Theorem 2 of the inspected preprint. The paper's proof uses the eigen-equation, projects away from the target cluster and bounds eigenvalue shifts. [Yu, Wang and Samworth, §2](https://arxiv.org/abs/1405.0680v1)

For a rank-one check, use a covariance \(\mathrm{diag}(1+g,1)\) with symmetric off-diagonal perturbation \(\epsilon\). Direct diagonalization yields \(\tan 2\theta=2\epsilon/g\) on the branch near zero. As \(\epsilon/g\to0\), \(\theta\simeq\epsilon/g\); with \(g=0\) the population axes are arbitrary. A repeated eigenvalue *inside* a separated cluster does not spoil its subspace. It does make labels assigned to individual eigenvectors ambiguous. After fitting an environmental-noise subspace, a filter that rejects its span can be stable even when plots of individually ordered eigenvectors vary considerably.

To obtain a probability bound one must also bound the relevant norm of the estimated covariance error and justify any dependence across training windows. A sample gap alone is uncertain. If \(\|E\|_{\rm op}\le e\) on a justified event, the population boundary gaps are at least the observed boundary gaps minus \(2e\) by the eigenvalue perturbation inequality. A nonpositive lower bound supplies no certificate. This distinction matters for three detectors as well as many features; no large-\(p/n\) limit enters the theorem. A large bound is uninformative and does not prove a large physical rotation. Reusing the test observation to fit the eigenspace also changes a subsequent projection statistic's null law.

[Inspected source edition](https://arxiv.org/abs/1405.0680v1)
