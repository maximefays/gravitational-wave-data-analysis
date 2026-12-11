---
id: RMT-WISHART-LOWER-001
title: Lower covariance edge and inverse instability
domain: cross-disciplinary
status: source-reviewed
summary: Use the lower soft edge to diagnose inverse amplification in a rectangular,
  real white training model.
aliases:
- smallest eigenvalue
- hard edge
- reflected Tracy–Widom
prerequisites:
- RMT-WISHART-UPPER-001
related_concepts:
- PROB-WISHART-PRECISION-001
- RMT-GAP-001
sources:
- PAPER-MA-WISHART
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Lower covariance edge and inverse instability

For the real scatter \(A=X^TX\) with \(n\) independent standard normal rows of dimension \(p\), inverse amplification is governed by the smallest eigenvalue, even when the largest one is unremarkable. Ma (v1, Eqs. 5–6 and Theorem 2) considers \(n\ge p+1\), \(p,n\to\infty\), \(n/p\to\gamma>1\) finite. Set \(a=\sqrt{n-1/2},b=\sqrt{p-1/2},m=(a-b)^2, s=(a-b)(b^{-1}-a^{-1})^{1/3},t=s/m\). For dimensionless scatter use \(Z=(\log\lambda_{\min}(A)-\log m-t^2/8)/t\); the limiting CDF is \(1-F_1(-z)\). The source's second-order left-tail absolute-error bound assumes sufficiently large even \(p\). Express any physical covariance relative to a stated reference variance before taking its logarithm.

With \(S=A/n\), \(\log\|S^{-1}\|_{\rm op}=\log n-\log\lambda_{\min}(A)\): reflection from inversion reverses the tail again. For fixed \(p/n=c<1\) the leading lower endpoint of \(S\) is \((1-\sqrt c)^2\). As \(c\uparrow1\), this positive lower bound approaches zero. The log soft-edge theorem requires the ratio bounded away from the square limit; inserting \(n=p\) directly gives \(m=0\). For \(p>n\), \(S\) has an exact null space of dimension at least \(p-n\). A pseudoinverse then discards components in that null space. A ridge inverse assigns them gain \(1/\eta\), controlled by the chosen regularization alone.

Even if the smallest eigenvalue has a calibrated white-null quantile, it identifies a worst possible gain. For independent Gaussian test noise with identity covariance and a conditional fitted inverse \(M\), a linear score \(h^TMd\) has null variance \(h^TM^2h\). Only its alignment with the weak training eigenspaces determines whether that score experiences the worst gain. This distinguishes a threshold for ill-conditioning from a false-alarm probability for an event.

[Inspected publication](https://arxiv.org/abs/1203.0839v1)
