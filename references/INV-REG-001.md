---
id: INV-REG-001
title: Which waveform components does a regularized network fit measure?
domain: cross-disciplinary
status: source-reviewed
summary: Resolve regularized estimates into data-constrained and prior-constrained modes, and propagate each kind
  of uncertainty.
aliases:
- linear inverse problem
- nonlinear inverse problem
- Tikhonov
- Gaussian prior
- variational regularization
- resolution matrix
- identifiability
prerequisites:
- NET-RECON-001
related_concepts:
- NET-CONSTRAINT-001
- SGWB-MARG-001
- PE-FISHER-001
sources:
- PAPER-STUART-2010
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Which waveform components does a regularized network fit measure?

For a fixed sky and noise covariance, stack independent real quadratures across detectors or times. Let the forward map be \(g(h)\), with data \(d=g(h)+n\), \(n\sim N(0,C)\), and independent prior \(h\sim N(m,K)\). Use positive definite \(C,K\) on the chosen coordinates. In finite dimensions the posterior mode minimizes \(\|C^{-1/2}(d-g(h))\|^2/2+\|K^{-1/2}(h-m)\|^2/2\). Both terms are dimensionless. This identifies the penalty precision and its units. An arbitrary smoothing matrix with a null space requires a separate treatment of unpenalized directions. [Stuart, §2.2, Eqs. (2.5)–(2.12)](https://doi.org/10.1017/S0962492910000061)

**Resolution versus uncertainty.** For linear \(g(h)=Fh\), define \(z=K^{-1/2}(h-m)\), \(y=C^{-1/2}(d-Fm)\), \(A=C^{-1/2}FK^{1/2}\). Write \(A=U\operatorname{diag}(s_i)V^T\). Completing the square gives posterior precision \(I+A^TA\) and mean equal to its inverse times \(A^Ty\). In right singular direction \(i\), the mean estimate is \(s_i u_i^Ty/(1+s_i^2)\). Its conditional expectation at fixed true coefficient is the coefficient times \(s_i^2/(1+s_i^2)\). The posterior variance is \(1/(1+s_i^2)\), whereas the repeat-noise variance of that estimator at fixed truth is \(s_i^2/(1+s_i^2)^2\). At zero response the estimate always equals the prior mean and its posterior retains the prior variance. A quiet reconstruction in that mode supplies no observational upper limit independent of the prior.

**Nonlinear case.** Linearize the whitened map at a proposed solution to diagnose directions with small local change. Gauss–Newton uses the Jacobian Gram matrix, dropping residual-weighted second derivatives. An invertible local curvature can coexist with multiple posterior modes. For the scalar response \(g(h)=h^2\), any nonzero solution and its negative have identical likelihoods at every noise level. A symmetric prior preserves the ambiguity. In a waveform fit, marginalize over competing sky solutions or report the dependence on conditioning. The point estimate omits the probability volume needed for signal-versus-glitch evidence. [Stuart, §§2.3 and 5.3](https://doi.org/10.1017/S0962492910000061)

For computation, solve the augmented least-squares system with rows \([A;I]\) and right-hand side \([y;0]\). Record the spectrum in prior units, the resolution gains, and any prior or sky selection performed using these data. A comparison between different hyperparameters by maximizing posterior height confounds prior normalization and fit. The modal expressions above are an independent finite-dimensional calculation. Detector transfer assumes the response and covariance used to whiten the model are appropriate.
