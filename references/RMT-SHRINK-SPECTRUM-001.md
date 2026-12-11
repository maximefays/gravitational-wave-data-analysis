---
id: RMT-SHRINK-SPECTRUM-001
title: Nonlinear bulk eigenvalue shrinkage via the Stieltjes boundary
domain: cross-disciplinary
status: source-reviewed
summary: Connect a global empirical spectral distribution to covariance and precision
  coefficients under proportional growth.
aliases:
- nonlinear shrinkage
- Stieltjes transform
- spectral deconvolution
prerequisites:
- RMT-SHRINK-ORACLE-001
related_concepts:
- RMT-SPIKE-001
- RMT-WISHART-LOWER-001
sources:
- PAPER-LEDOIT-NONLINEAR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Nonlinear bulk eigenvalue shrinkage via the Stieltjes boundary

Let \(S=Y^TY/n\), \(Y=XC^{1/2}\), where the \(n\times p\) matrix \(X\) has real iid standardized entries. Under §2 assumptions A1–A4 of Ledoit and Wolf (2012), \(p/n\to c\in(0,1)\), \(C\) is deterministic and has a convergent spectral distribution with bounded positive support, and its individual eigenvalues stay uniformly inside a positive compact set. The analysis develops a regular bulk interval; the paper discusses extensions to finitely many intervals. With \(F\) the limiting *sample* spectral distribution, define \(m_F(z)=\int(x-z)^{-1}\,dF(x)\), \(b(\lambda)=\lim_{\eta\downarrow0}m_F(\lambda+i\eta)\). The sign convention determines the real part in the precision formula. The §3 Eqs. (3.4),(3.7) oracle coefficients are
\[
d(\lambda)=\frac{\lambda}{|1-c-c\lambda b(\lambda)|^2},\quad
a(\lambda)=\frac{1-c-2c\lambda\operatorname{Re}b(\lambda)}{\lambda}.
\]
Each denominator correction is dimensionless. The map uses the surrounding empirical spectrum through an estimate of the limiting transform. Plugging in a zero-bandwidth empirical transform evaluated at its own eigenvalue hits a pole; a spectral estimation step is integral to the method.

A check for \(C=I\) is the white Marchenko–Pastur boundary, \(\operatorname{Re} b=(1-c-\lambda)/(2c\lambda)\) inside the support. The quadratic \(c\lambda b^2+(\lambda+c-1)b+1=0\) gives \(|b|^2=1/(c\lambda)\). Substitution yields both oracle coefficients equal to 1, as required for every orientation in an isotropic population. At \(c>1\) the sample matrix has exact zero eigenvalues; directly evaluating the reciprocal expression there fails. This paper's oracle comparison is in normalized Frobenius loss. A single physical signal direction contributes only \(O(1/p)\) to its squared average loss when directional error stays bounded. Bulk consistency alone can leave a consequential matched-filter error in that direction.

For a GW application specify what each sampling row represents and whether the same covariance describes every row. Adjacent spectral windows, mixed detector states and signal-triggered selection can violate this experiment. Shrinkage then regularizes an empirical matrix, but the quoted oracle equivalence and a false-alarm threshold require distinct justifications.

[Inspected publication](https://arxiv.org/abs/1207.5322v1)
