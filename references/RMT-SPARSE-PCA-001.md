---
id: RMT-SPARSE-PCA-001
title: Testing for a sparse covariance spike
domain: cross-disciplinary
status: source-reviewed
summary: A sparse variance direction can be detectable below the dense spectral edge
  when the support search is charged to the null.
aliases:
- sparse PCA detection
- sparse largest eigenvalue
- spiked covariance testing
- restricted Rayleigh quotient
prerequisites:
- RMT-SPIKE-001
related_concepts:
- RMT-SPARSE-SDP-001
- STAT-TRIALS-001
sources:
- PAPER-BERTHET-SPCA
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Testing for a sparse covariance spike

Observe \(n\) independent centered real \(p\)-vectors with known unit isotropic covariance under \(H_0\). The alternative is \(\mathcal N(0,I+\theta vv^T)\), \(\theta>0,\|v\|=1,\|v\|_0\le k\). The unknown sparse direction represents a variance component, e.g. repeated excitation of a few whitened features with fluctuating random amplitudes. A deterministic burst in one matrix column changes that model. For sample covariance \(S=n^{-1}\sum_jx_jx_j^T\), define \(T_k=\max_{\|u\|=1,\|u\|_0\le k}u^TSu\). Equivalently, maximize the largest eigenvalue over all \(k\)-variable principal submatrices. [Berthet and Rigollet, §§3–5](https://arxiv.org/abs/1202.5070v3)

For fixed known \(v\), \(nv^TSv\) is \(\chi^2_n\) under \(H_0\) and \((1+\theta)\chi^2_n\) under that alternative. Profiling a direction rewards noise fluctuations too. On a given support a finite cover of the unit sphere controls the maximum Rayleigh quotient; a union bound also charges \(\log {p\choose k}\). In the small-deviation regime the upper separation scale is of order \(\sqrt{(k\log(ep/k)+\log(1/\delta))/n}\) at error level \(\delta\), with additional linear-over-\(n\) terms outside that regime. Theorem 4.1 specifies constants and its \(\bar\theta\le1\) condition. Theorem 5.1 gives a testing lower bound using a mixture over sparse directions with a different logarithmic factor; equating those factors for all \(k,p\) overstates the result.

At \(k=1\) the statistic is the largest sample variance. Here the coordinates are independent under the stated null, so \(\Pr(T_1\le t)=F_{\chi^2_n}(nt)^p\). This exact check shows why a one-coordinate threshold is unsafe. At \(k=p\) the unrestricted sample eigenvalue is recovered; importing a sparse-support advantage then has no basis. For a GW application identify independent feature vectors, the coordinate basis defining sparsity, and the whitened covariance under the null. Noise covariance estimated from limited independent data already changes the null law. Choosing \(k\) and learning a sparsifying representation on candidates is additional selection. Successful detection of covariance inflation alone gives neither a consistent sparse eigenvector nor an astrophysical label.

[Inspected source edition](https://arxiv.org/abs/1202.5070v3)
