---
id: TF-HESSIAN-001
title: Subpixel ridge normals and coordinate geometry
domain: signal-processing
status: source-reviewed
summary: Localize a differentiable time-frequency ridge and expose the metric choice
  hidden in a Hessian eigenvector.
aliases:
- Steger ridge
- Hessian normal
- subpixel localization
- Gaussian derivative
prerequisites:
- TF-RIDGE-001
related_concepts:
- TF-RIDGESCALE-001
- BURST-GRAPH-001
sources:
- PAPER-ANDERSON-RIDGES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Subpixel ridge normals and coordinate geometry

Write the smoothed image as (H(u,v)) in dimensionless coordinates (u=t/t_0,v=f/f_0). For a straight bright ridge, steepest negative curvature is in a unit normal direction (n), the eigenvector of the Hessian with strongest curvature magnitude. Require a negative normal eigenvalue (λₙ), a zero normal derivative, and sufficient separation from the other principal curvature to define an orientation. The source obtains candidate ridge points from directional stationarity and joins them with hysteresis thresholds; the ridge may have a nonzero tangential gradient. If looking for dark troughs the curvature sign changes. [Anderson and Balasubramanian, §III, Eqs. (3.1)–(3.6)](https://arxiv.org/abs/gr-qc/9905023v2)

A local Taylor expansion holding the estimated normal fixed gives the transverse offset (δ = −n^T∇ H/(n^T∇^2H n)). In a regular grid one may retain an offset inside the tested cell; a displacement outside it, a near-zero denominator, or rapidly turning eigenvectors invalidate this local approximation. For (H=A(v)-b(u-mv)^2/2) take (A) constant and (b>0). The high ridge is the line (u=mv); its normal is proportional to ((1,-m)) and the other eigenvalue is zero. At an isotropic point peak the equal eigenvalues leave no distinguished line direction, however strong the amplitude.

Changing a plotting axis from Hz to kHz changes raw Hessian eigenvectors unless scales are transformed consistently. Physical curvature terms (H_{tt},H_{tf},H_{ff}) carry incompatible units for an ordinary Euclidean eigenproblem; rescale derivatives to (t_0^2H_{tt},t_0 f_0H_{tf},f_0^2H_{ff}). Distinct physical scale choices intentionally privilege distinct slopes. Subpixel precision concerns a local smooth shape conditioned on its selection; it implies neither a sampled strain phase nor a calibrated arrival-time error.

[Inspected source edition](https://arxiv.org/abs/gr-qc/9905023v2)
