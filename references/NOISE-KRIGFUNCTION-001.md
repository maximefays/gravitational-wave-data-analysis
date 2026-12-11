---
id: NOISE-KRIGFUNCTION-001
title: Spatial prediction of a gravity functional from point witnesses
domain: noise-subtraction
status: analytically reviewed
summary: Propagate a spatial covariance through the actual Newtonian target and sensor
  operators before interpreting a posterior residual.
aliases:
- Gaussian process regression
- kriging
- linear functionals
- gravity gradients
prerequisites:
- NOISE-WIENER-001
related_concepts:
- NOISE-PSARRAY-001
sources:
- PAPER-KANAGAWA-KERNEL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Spatial prediction of a gravity functional from point witnesses

A spatial covariance field k(r,r′) in displacement squared does not by itself specify the quantity to subtract from strain. Represent the desired instantaneous acceleration as T=L u for an explicitly chosen linear gravity functional L, and the witness vector as y=H u+ε for measurement functionals H_i that can include component, averaging and calibration. For a known mean, center all variables first. For real jointly Gaussian fields and independent centered sensor errors with covariance R, the blocks of their joint covariance are

    K_TT = L k Lᵀ,   K_Ty = L k Hᵀ,   K_yy = H k Hᵀ + R.

Here operator products act on the two arguments of the kernel; integrals require existence in mean square. Thus K_Ty can have units of acceleration times displacement, and K_Ty K_yy⁻¹ y has units of acceleration. Conditional Gaussian prediction gives this last expression for the mean and K_TT−K_Ty K_yy⁻¹ K_yT for the variance. Complete the square in the joint Gaussian or minimize the residual second moment over linear weights to check the signs. The latter derivation needs only second moments and yields an orthogonal linear predictor. Conditioning on a nonlinear non-Gaussian field can give a different predictor.

For a normalized volume average over region V, K_Ty,i is the weighted integral of the point-sensor kernel over V. Replacing it by k at the nearest location can fail exactly: if a symmetric field has a covariance even in each coordinate relative to the origin and the target is its odd-weighted moment, a central point can have zero cross covariance despite high pointwise variance. Conversely a signed pair of measurements may observe that moment. Specify the boundary, cavity and direction of the Newtonian functional before claiming interpolation accuracy for gravitational noise. Source locators are Kanagawa et al., v3 §§4.2–4.4 and Theorem 6.1. The operator construction and symmetry example are independent transfers. [Inspected manuscript](https://arxiv.org/abs/2506.17366v3)
