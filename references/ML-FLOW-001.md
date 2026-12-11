---
id: ML-FLOW-001
title: Neural posterior proposals, evidence and missing modes
domain: machine-learning
status: analytically-checked
summary: Use conditional flows and importance weights to reason about posterior accuracy
  and uncertainty under a specified likelihood.
aliases:
- normalizing flows
- DINGO
- neural posterior estimation
- importance sampling
- effective sample size
- uncertainty estimation
- simulation-based calibration
prerequisites:
- BAYES-EVID-001
related_concepts:
- ML-LATENT-001
- ML-SBC-001
- ML-CONFORMAL-SHIFT-001
sources:
- PAPER-DAX-2023
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Neural posterior proposals, evidence and missing modes

For fixed observed data \(d\), an invertible differentiable map \(\theta=T_\phi(u;d)\) transports a tractable base density \(p_U\) into a conditional density
\[
q_\phi(\theta\mid d)=p_U(u)\left|\det\frac{\partial T_\phi}{\partial u}\right|^{-1},\quad u=T_\phi^{-1}(\theta;d).
\]
A scalar expansion \(T(u)=a u\) divides the density by \(|a|\), preserving total mass. Triangular transformations make a log determinant a sum of log diagonal terms. Parameters such as masses and times have units; densities require the Jacobian for their chosen coordinates. With finite conditional entropy, the population negative log likelihood decomposes as
\[
E_{p(\theta,d)}[-\log q_\phi(\theta\mid d)]
=H_p(\theta\mid d)+E_{p(d)} D_{\rm KL}\!\left(p(\theta\mid d)\,\|\,q_\phi(\theta\mid d)\right).
\]
The expectation weights observations by the simulator's prior predictive law. If the flow family contains the true conditional law and optimization reaches the global population minimum, its KL vanishes for \(p(d)\)-almost every observation. A restricted family trades approximation error across observations through its shared parameters. Small average error can conceal poor fits for rare high-SNR events. A conditional density alone does not determine the evidence. [Dax et al., method on p. 2](https://arxiv.org/abs/2210.05686v2)

**Correcting with the specified likelihood.** Draw independent \(\theta_i\sim q(\cdot\mid d)\) and compute \(w_i=L(d\mid\theta_i)\pi(\theta_i)/q(\theta_i\mid d)\). If \(q>0\) wherever the target has mass, \(\hat Z=n^{-1}\sum_i w_i\) is unbiased because integration against \(q\) cancels the proposal density. The self-normalized posterior moment \(\sum_i w_i g_i/\sum_i w_i\) is a ratio estimator and can have finite-sample bias. A finite second moment of weights is needed for customary Monte Carlo standard errors. Equal realized weights imply \(n_{\rm eff}=(\sum_iw_i)^2/\sum_iw_i^2=n\), an internal diagnostic, with the following important exception to its interpretation. If half of the exact probability is in a disjoint region where \(q=0\) and \(q\) exactly matches the target normalized on the retained region, every weight equals \(Z/2\). The reported sample efficiency is perfect and evidence is biased by half. An extremely small but nonzero proposal mass can produce a similar observed diagnostic at finite \(n\), even though \(\hat Z\) is unbiased over repetitions.

**How to use in GW reasoning.** Dax et al. use a neural proposal for cataloged BBHs and evaluate waveform likelihoods on proposal draws. A correct physical likelihood is still required. An erroneous noise model can yield high effective sample size for the wrong posterior. Compare independent samplers, parameter marginals and likelihoods, and inspect detached modes and high-weight tails. For a posterior set \(C(d)\) of exact mass \(c\), the tower property gives \(P(\theta\in C(d)\mid d\in B)=c\) in every positive-probability bin \(B\) of the observed data under the model joint law. A bin of **measured** SNR is one example. A bin of **true injected** SNR or source morphology can select parameters within one posterior, so even exact inference can yield coverage different from \(c\) there. For example, with \(\theta\sim U[0,1]\) and uninformative data, \([0,0.9]\) has exact 90% posterior mass and zero coverage among injections with \(\theta>0.9\). To diagnose flow approximation in a truth-defined subgroup, compare its coverage to trusted posterior inference on the same simulated cases and subgroup. [Talts et al., simulation-based calibration under the joint generative model](https://arxiv.org/abs/1804.06788)

A Bayes factor needs the evidence of each hypothesis under compatible data conventions. Calibrating a transient-detection statistic also requires a search background and livetime. [Dax et al., Table II and supplemental discussion of mass coverage](https://arxiv.org/abs/2210.05686v2)

## A diagnostic that tests whether data were used

A posterior sampler that always returns independent draws from the simulation prior will pass several marginal checks. In a prior-predictive simulation the injected parameter itself has that same unconditional law, so its randomized scalar parameter rank is uniform. Evaluate a data-dependent discrepancy on all draws and the truth using the same measurements. Under an exact sampler they are exchangeable conditional on the measurements. The likelihood of the observation or a coherent network residual can reveal an ignored sky or phase constraint. Even this diagnostic has limited power against errors that leave its chosen projection invariant. ML-SBC-001 derives an explicit 3/4 versus 1/2 rank probability. ML-CONFORMAL-SHIFT-001 treats the different problem of transporting a prediction interval across populations.
