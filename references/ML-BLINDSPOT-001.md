---
id: ML-BLINDSPOT-001
title: Blind-spot regression with correlated coefficient noise
domain: machine-learning
status: analytically-checked
summary: Use an orthogonality identity to decide which coordinates may supervise one
  another in unpaired denoising.
aliases:
- Noise2Self
- blind-spot architectures
- masked regression
- J-invariance
prerequisites:
- ML-DENOISE-001
related_concepts:
- ML-DENOISE-001
- DSP-WINDOW-001
sources:
- PAPER-BATSON-ROYER
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Blind-spot regression with correlated coefficient noise

Write x=y+n for a finite vector of noisy strain samples or real quadratures. For an index block J, let f_J depend only on x outside J. Assume square integrability and E[n_J|y,x_out]=0. Conditional unbiased measurements with independent block noises given y suffice. Subtracting losses gives

    E ||f_J−x_J||² − E ||f_J−y_J||²
      = E ||n_J||² − 2 E [(f_J−y_J)ᵀ n_J].

The last term vanishes by conditioning. The two objectives differ by a constant (strain squared in sample coordinates), so the population minimizer estimates E[y_J|x_out]. This restricted predictor keeps only the waveform component predictable from the retained coordinates. A burst confined to a masked block, with independent random sign given all outside samples, has zero conditional mean even at arbitrarily large amplitude. That block's standalone energy can still distinguish signal from noise.

**A noise-only counterexample.** Let two centered noise coordinates have equal variance and correlation ρ. A linear blind-spot fit predicts x₁ by a x₂. Self-risk is σ²(1+a²−2aρ) so the optimal slope is ρ. For pure noise the true waveform is zero and its recovery loss is σ²a². The same training objective now rewards copying a noise fluctuation. Overlapping time-frequency atoms provide a physical route to this situation even with white input. A detector label also does not guarantee independent environmental disturbances. If a model can see the target through a skip connection, neighboring transforms, normalization or feature construction, the measurability premise fails.

Choose the withheld unit in the actual transformed covariance, sum the risks over the chosen partition, and describe whether predictions target real quadratures or a nonlinear magnitude. Squared complex errors use a real part of a Hermitian cross term. Satisfying the identity for MSE supplies no matched-FAR weak-event ranking.

**Evidence.** Manuscript §2 Propositions 1–2 and §5. The correlated-noise regression and masked-burst limits are analytical transfer checks. [Inspected manuscript](https://arxiv.org/abs/1901.11365v2)
