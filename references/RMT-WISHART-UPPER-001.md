---
id: RMT-WISHART-UPPER-001
title: Upper soft edge of a real white sample covariance
domain: cross-disciplinary
status: source-reviewed
summary: Translate a Tracy–Widom quantile for a real white Wishart scatter into the
  units of a covariance eigenvalue.
aliases:
- Tracy–Widom F1
- upper soft edge
- largest latent root
prerequisites:
- PROB-WISHART-PRECISION-001
related_concepts:
- RMT-SPIKE-001
- RMT-WISHART-LOWER-001
sources:
- PAPER-MA-WISHART
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Upper soft edge of a real white sample covariance

Write \(X\in\mathbb R^{n\times p}\) for independent real Gaussian rows of covariance \(vI_p\), known variance \(v>0\), and known zero mean. Their scatter is \(A=X^TX\); a reported covariance may use divisor \(d>0\), giving \(S=A/d\). Centering \(N\) rows by their fitted common mean instead gives scatter degrees of freedom \(n=N-1\); the divisor in the reported covariance is a separate choice. The dimensionless scatter \(A/v\) has the white Wishart law. Ma (v1, Eqs. 1,4 and Theorem 1) uses \(a=\sqrt{n-1/2}, b=\sqrt{p-1/2}\), \(\mu=(a+b)^2\), \(\sigma=(a+b)(a^{-1}+b^{-1})^{1/3}\). With \(n/p\to\gamma\in(0,\infty)\), the real upper-edge pivot for scatter is \((\lambda_{\max}(A)/v-\mu)/\sigma\) with limiting CDF \(F_1\). The stated second-order CDF error bound assumes \(n\ne p\), sufficiently large even \(\min(n,p)\), and controls absolute error for \(s\ge s_0\) by \(C(s_0)\min(n,p)^{-2/3}e^{-s/2}\).

For the covariance \(A/d\), the approximate upper-tail threshold is \((v/d)[\mu+\sigma F_1^{-1}(1-\alpha)]\), in variance units. At \(v=1,d=n\), substitution shows its centering tends to \((1+\sqrt{p/n})^2\) to leading order, with fluctuations on the \(n^{-2/3}\) scale for comparable dimensions. Using the bulk endpoint itself discards those fluctuations. A near-critical spike changes the problem to a deformed edge; this white law alone cannot distinguish an astrophysical population spike from an instrumental one. The error concerns a single matrix and gives no relative-error guarantee at a requested far-tail probability. Selecting a time block, a feature map or a bandwidth after inspecting its largest eigenvalue changes that target.

For \(p=1\) standardized scatter \(A/v\) is exactly \(\chi_n^2\) with standard deviation \(\sqrt{2n}\). Increasing only \(n\) gives a Gaussian standardized limit. This finite-network example explains why many background windows cannot put two or three detector channels in the proportional-dimensional regime. Stacked features may enlarge \(p\) only after accounting for their joint noise model. Proper complex Fourier samples also call for a different edge law.

[Inspected publication](https://arxiv.org/abs/1203.0839v1)
