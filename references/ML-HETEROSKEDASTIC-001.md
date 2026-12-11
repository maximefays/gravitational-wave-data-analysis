---
id: ML-HETEROSKEDASTIC-001
title: Learning a conditional variance and the attenuation of large residuals
domain: machine-learning
status: source-reviewed
summary: Derive what a Gaussian heteroscedastic loss estimates and why learned weighting
  can hide systematic signal loss.
aliases:
- heteroscedastic regression
- learned loss attenuation
- Gaussian negative log likelihood
prerequisites:
- ML-TRANSFER-001
related_concepts:
- ML-PRED-VARIANCE-001
- ML-DENOISE-001
sources:
- PAPER-KENDALL-UNCERTAINTY
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Learning a conditional variance and the attenuation of large residuals

For scalar label \(y\) given input \(x\), predict \(\mu(x)\) and \(s(x)=\log(v(x)/v_{\rm ref})\), where \(v_{\rm ref}>0\) carries the squared label units. The Gaussian negative log likelihood up to a measurement-unit-dependent constant is
\[
\ell=\tfrac12\big[(y-\mu)^2e^{-s}/v_{\rm ref}+s\big].
\]
The mean gradient is weighted by \(1/v\). The log variance term is essential; omitting it allows arbitrarily inflated uncertainty to remove a residual penalty. At fixed \(x\) and fixed \(\mu\), minimizing expected loss gives \(v=E[(Y-\mu)^2\mid x]\). If the mean is unrestricted, the joint optimum is conditional mean and variance when the latter is positive and finite. This moment property also holds under a non-Gaussian conditional distribution; Gaussian tail probabilities need the stronger distributional assumption. [Kendall and Gal, §3.2 and §4](https://arxiv.org/abs/1703.04977v2)

If the fitted waveform mean misses a feature by bias \(b\), the best variance conditional on that mean contains \(b^2\) plus the irreducible conditional variance. A high estimated variance along a weak chirp may thus signal model bias, heterogeneous observations, mixtures of unresolved waveforms, or label error. For noiseless deterministic labels fitted exactly, the formal optimum tends to zero variance and the density objective is unbounded below. Floors, explicit measurement error and validation of calibration then matter.

In GW applications distinguish a predictive waveform uncertainty conditional on inputs from the independent-noise PSD needed for a matched filter. A model trained with a heteroscedastic objective might reduce influence of unusual glitch examples or systematically underfit rare astrophysical morphologies. Per-coordinate variances likewise omit correlated timing or phase errors. They become a usable spacetime precision model only after validating the joint conditional residual law. A whitened residual or uncertainty-normalized anomaly score chosen from the same observation must be calibrated on the complete search design; good conditional mean loss does not prove a false-alarm tail.

[Inspected source edition](https://arxiv.org/abs/1703.04977v2)
