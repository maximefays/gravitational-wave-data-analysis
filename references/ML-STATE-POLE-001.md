---
id: ML-STATE-POLE-001
title: Sampling interval, stability and hidden transients in a state-space network
domain: machine-learning
status: source-reviewed
summary: Derive how discretization moves continuous poles and why stable eigenvalues
  alone cannot exclude transient glitch amplification.
aliases:
- bilinear discretization
- state-space stability
- non-normal transient
- memory length
prerequisites:
- ML-STATE-FILTER-001
related_concepts:
- RMT-GRAM-GAP-001
- NOISE-WIENER-001
sources:
- PAPER-GU-S4
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Sampling interval, stability and hidden transients in a state-space network

For continuous state dynamics \(\dot x=Ax+Bu\) with step \(\Delta\), the source's bilinear rule gives \(\bar A=(I-\Delta A/2)^{-1}(I+\Delta A/2)\) and \(\bar B=(I-\Delta A/2)^{-1}\Delta B\). The normalization treats \(u\) as the interval forcing in this discretization. If \(A\) has units s\(^{-1}\), its discrete eigenvalues are dimensionless. A continuous pole \(\lambda\) maps to \(z=(1+\Delta\lambda/2)/(1-\Delta\lambda/2)\). For \(\Re\lambda<0\), \(|1+\Delta\lambda/2|^2<|1-\Delta\lambda/2|^2\), so \(|z|<1\). A stable scalar pole has e-fold memory \(-\Delta/\log |z|\) in seconds. Reusing the discrete pole after doubling the sampling frequency halves physical memory. [Gu et al., §2.3 and Appendix C](https://arxiv.org/abs/2111.00396v3)

Even with all poles inside the unit disc, non-normal transitions can amplify a transient. For \(\bar A=\left(\begin{smallmatrix}a&M\\0&a\end{smallmatrix}\right)\), \(0<a<1\), the off-diagonal entry of \(\bar A^j\) is \(jMa^{j-1}\). Increasing \(M\) leaves the eigenvalues unchanged while increasing the amplitude delivered from state 2 to state 1. Whether that amplitude reaches an observable strain estimate depends on \(B,C\). For a stable filter driven by independent zero-mean input with covariance \(S_u\), the steady-state covariance solves \(P=\bar A P\bar A^H+\bar B S_u\bar B^H\); finite covariance does not exclude large excursions from rare non-Gaussian forcing.

A physically reusable model should state whether time steps are physical or normalized sequence indices. When switching sample rates, recompute the discrete mapping from the continuous parameters if that is how the model is parameterized, then inspect the corrected observable impulse response. A state-space model fitted at one rate can encode dataset-specific aliasing and bandwidth even when a formal continuous parameterization exists. Compare transients at equal physical delay and search significance before interpreting long-memory performance as a detection gain.

[Inspected source edition](https://arxiv.org/abs/2111.00396v3)
