---
id: INV-SPARSE-001
title: When can sparse coefficients identify a coherent waveform?
domain: cross-disciplinary
status: source-reviewed
summary: Check identifiability of the projected dictionary, choose a noise radius or penalty, and separate waveform
  denoising from search significance.
aliases:
- sparse representations
- compressed sensing
- dictionary learning
- basis pursuit denoising
- LASSO
- proximal gradient
- soft thresholding
- convex optimization
prerequisites:
- NET-PROJ-001
related_concepts:
- INV-REG-001
- ML-TRANSFER-001
- STAT-TRIALS-001
sources:
- PAPER-CANDES-ROMBERG-TAO-2006
- PAPER-TORRES-FORNE-2016
- PAPER-PARIKH-BOYD-2014
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# When can sparse coefficients identify a coherent waveform?

Write a whitened real network record as \(y=B a+e\), where \(B=C^{-1/2}F D\) includes the detector response and waveform synthesis dictionary \(D\). Stack time samples or independent real quadratures consistently. For a known noise bound \(\|e\|_2\le\epsilon\), minimize \(\|a\|_1\) subject to the same residual bound. If \(\delta_k\) bounds the distortion of squared length for *every* vector supported on at most \(k\) atoms, then \(\delta_{3s}+3\delta_{4s}<2\) suffices for error of order \(\epsilon+\|a-a_s\|_1/\sqrt{s}\), where \(a_s\) keeps the largest \(s\) coefficients. The theorem is deterministic conditional on the bound and matrix. Whitened Gaussian noise has unbounded norm, so a chosen radius has an associated coverage probability. Oversampling a redundant time-frequency transform changes the noise geometry. [Candès, Romberg and Tao, v2, Eqs. (4)–(6), Theorems 1–2](https://arxiv.org/abs/math/0503066v2)

**Geometry before optimization.** For a candidate sparse solution supported on \(S\), any feasible noiseless perturbation lies in \(\ker B\). If every nonzero such perturbation \(v\) satisfies \(\|v_S\|_1<\|v_{S^c}\|_1\), the triangle inequality gives \(\|a+v\|_1>\|a\|_1\). Conversely two identical projected columns admit distinct one-sparse explanations at equal cost. Even perfect recovery of their common detector waveform cannot assign its source. Verify the *projected* atoms after whitening, masking, aligning the sky and applying antenna factors.

**Computing a penalized fit.** With normalized columns and dimensionless coefficients minimize \(\|Ba-y\|_2^2/2+\lambda\|a\|_1\). A quadratic majorant of the residual at \(a\) has center \(a-tB^T(Ba-y)\) and curvature \(1/t\ge\|B\|_2^2\). Its minimizer soft-thresholds each coordinate at \(t\lambda\), from the scalar subgradient of absolute value. For complex coefficients penalized by magnitude, shrink radially and preserve phase. At \(a=0\) the optimality condition is \(\|B^Ty\|_\infty\le\lambda\). A weak signal can disappear even when its model is exact. The relation between penalty and achieved residual depends on the observation. [Parikh and Boyd, author PDF §§4.2, 6.5.2, 7.1](https://web.stanford.edu/~boyd/papers/pdf/prox_algs.pdf)

**Learning the atoms.** Jointly minimizing reconstruction error and a coefficient penalty over many examples and the dictionary requires an atom-norm bound, since scaling an atom up and its coefficients down leaves the prediction fixed. Alternating coding and dictionary updates is nonconvex. Torres-Forné et al. used numerical-relativity catalogs, noisy injections and a GW150914 reconstruction. Their tests concern recovery for particular dictionaries and tunings. Their glitch false-alarm study was left open. A coherent extension places the shared dictionary before the detector response and compares it with site-specific glitch dictionaries. Refit or freeze every adaptive choice within the calibration design, including a search over time, scale, dictionary or sky. [Torres-Forné et al., §§II and VII, Fig. 13](https://arxiv.org/abs/1612.01305v1)
