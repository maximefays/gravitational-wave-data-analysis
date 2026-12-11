---
id: FAIL-CLEAN-GUIDE-001
title: Applying a clean detector likelihood to a diffusion-corrupted waveform
summary: Guidance at an intermediate noise level must account for the uncertainty of the clean waveform given the artificial latent.
related_concepts: [ML-GUIDANCE-001, ML-REVERSE-SDE-001, INV-REG-001]
sources: [PAPER-SONG-SDE]
---

Take a unit normal waveform, add independent unit normal corruption to obtain \(X_t=x\), and independently observe \(Y=X_0+\epsilon\) with unit noise variance. Then \(X_0\mid x\sim N(x/2,1/2)\), so \(Y\mid x\sim N(x/2,3/2)\). The correct observation score at the noisy latent is \((y-x/2)/3\). Direct clean-likelihood substitution gives \(y-x\). Even at \(x=0\) the latter is three times the correct force when \(y\ne0\).

Specify which likelihood each guidance term evaluates and derive or approximate the integral over the unobserved clean waveform. With an approximate learned conditional law, use an analytically solvable forward model to inspect covariance and mean errors before interpreting a posterior. A credible residual waveform can coexist with incorrect uncertainty in weak network directions. [Song et al., §5 and Appendix I](https://arxiv.org/abs/2011.13456v2)
