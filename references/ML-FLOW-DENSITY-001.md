---
id: ML-FLOW-DENSITY-001
title: Likelihood from a probability flow and its dependence on the density being
  modeled
domain: machine-learning
status: source-reviewed
summary: Use the divergence sign and terminal density to derive a model likelihood,
  then determine whether it is the density ratio required for detection.
aliases:
- probability flow likelihood
- continuous change of variables
- instantaneous change of variables
prerequisites:
- ML-REVERSE-SDE-001
related_concepts:
- ML-FLOW-001
- STAT-DECISION-001
sources:
- PAPER-SONG-SDE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Likelihood from a probability flow and its dependence on the density being modeled

Let the smooth ODE \(\dot x=v(x,t)\) map data \(x_0\) at zero to terminal \(x_T\). For a regular invertible flow the continuity equation along the transported point gives \(d\log p_t(x_t)/dt=-\nabla\cdot v(x_t,t)\). Integrating yields
\[
\log p_0(x_0)=\log p_T(x_T)+\int_0^T\nabla\cdot v(x_t,t)\,dt .
\]
For \(v=ax\) in \(d\) dimensions \(x_T=e^{aT}x_0\), the additive correction is \(daT\), agreeing with the logarithm of the forward Jacobian determinant. This check fixes a sign that reverses when integrating from the latent end to the data end. Song et al. apply the identity to the probability-flow velocity associated with a learned score field. [Song et al., §4.3 and Appendix D.2](https://arxiv.org/abs/2011.13456v2)

The divergence integral is dimensionless. A density itself has units inverse to the chosen coordinate volume. An invertible common preprocessing introduces a Jacobian in each hypothesis; it cancels in a likelihood ratio when the same map is applied under both hypotheses. If a separate data-adaptive transform is fitted for each hypothesis, the Jacobians and fitted-model treatment need explicit examination. Using a tractable assumed \(p_T\), an approximate score and a numerical divergence estimate yields a model likelihood with approximation error. A differentiable vector field alone does not ensure the chosen endpoint matches the true diffusion terminal law.

For a simple example let noise be \(N(0,1)\) and signal-plus-noise \(N(a,1)\), \(a>0\). A noise-only density anomaly ranks \(x\) and \(-x\) equally; the log likelihood ratio \(ax-a^2/2\) ranks them oppositely. An excellent learned background density does not uniquely determine the optimal signal ranking without specifying the alternative. Approximate flow likelihoods for both models may also accumulate different tail errors. Validate derivative signs and density change under a known map before interpreting any claimed likelihood, then calibrate the actual selected event score independently of density fit quality.

[Inspected source edition](https://arxiv.org/abs/2011.13456v2)
