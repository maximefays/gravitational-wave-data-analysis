---
id: NOISE-POWERFUNCTION-001
title: A deterministic interpolation-error certificate for a sparse sensor array
domain: noise-subtraction
status: analytically reviewed
summary: Translate a noiseless GP interpolation variance into a sharp worst-case error
  on a declared function class.
aliases:
- RKHS power function
- optimal recovery
- kriging variance
- worst-case error
prerequisites:
- NOISE-KRIGFUNCTION-001
related_concepts:
- INV-REG-001
sources:
- PAPER-KANAGAWA-KERNEL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# A deterministic interpolation-error certificate for a sparse sensor array

Fix a positive kernel and its reproducing kernel Hilbert space H. Suppose a target L and noiseless measurement functionals H_i are bounded on that space. Each has a representer r_L or r_i such that Lf=〈f,r_L〉. Every choice of weights w therefore evaluates an error functional with representer b=r_L−Σw_i r_i. The maximum absolute error over ||f||_H≤B equals B||b||_H: Cauchy–Schwarz gives the bound and f=B b/||b|| witnesses equality when b is nonzero. Minimize the norm by projecting r_L onto the measurement span. With Gram matrix G_ij=〈r_i,r_j〉 and c_i=〈r_i,r_L〉, this yields squared residual norm 〈r_L,r_L〉−cᵀG†c. A pseudoinverse removes exact measurement duplicates. Identical noiseless rows give the same projection regardless of their number.

For a GP using that kernel, the same residual norm squared is the posterior variance for the unmeasured target. A deterministic maximum over a bounded field class and a probabilistic standard deviation now share a number. Their conclusions differ: the former requires an actual norm bound B for site fields, while a probabilistic interval also uses a specified process law. A noise covariance R added to observations changes the optimum weights and introduces variance wᵀRw. It cannot be treated as an extra interpolation center. Scaling the kernel by a constant leaves noiseless interpolation weights unchanged while changing both the RKHS radius of a fixed physical field and the magnitude of the posterior variance. Thus a normalized interpolation map alone cannot validate a physical error bar.

Use the certificate to locate a spatial component to which a finite array is blind. Treat the extremal field as a diagnostic under the chosen kernel class; its likelihood in an underground site requires separate evidence. Kanagawa et al. v3 Theorems 4.9 and 5.7 treat the GP/RKHS dual interpretation and point interpolation. The extension to a bounded L follows by projection. [Inspected manuscript](https://arxiv.org/abs/2506.17366v3)
