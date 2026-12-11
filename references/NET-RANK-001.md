---
id: NET-RANK-001
title: Two-detector identifiability with free polarizations
domain: network-analysis
status: pilot
summary: Distinguish a measurement-space consistency test from conditional inversion
  of two polarization amplitudes.
aliases:
- two-detector paradox
- saturated signal model
- coaligned network
prerequisites:
- NET-PROJ-001
related_concepts:
- NET-NULL-001
- NET-RECON-001
- INFO-LECAM-001
- NET-HELICITY-001
- RMT-ANGLES-001
sources:
- PAPER-CHATTERJI-2006
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: true
  real_data_tested: false
---

# Two-detector identifiability with free polarizations

For two active detectors and two tensor polarizations at a given sky and frequency, suppose \(F\) is invertible and \(C\succ0\). Whitening is an invertible linear operation, so \(A=L^{-1}F\) is also invertible. For *any* detector vector \(d\), choosing \(h=F^{-1}d\) fits exactly. The model has \(P=I_2,\ Q=0\). Its energy statistic equals the total whitened power; waveform consistency imposes no residual constraint. As long as every trial sky gives an invertible response, an arbitrary different \(h_k\) can be selected at each sky and bin. At fixed physical \(C\), the maximized likelihood is therefore independent of sky in this model.

For example, \(F=((1,1),(1,-1))\) and a single-site glitch \(d=(1,0)^T\) give \(h=(1/2,1/2)^T\). The data determine two polarization coefficients algebraically **conditional on the sky and exact response**. This ability does not identify sky or astrophysical origin. Near alignment can make this conditional inversion statistically uninformative even while \(Q=0\). At exact rank one a null consistency check returns, while one polarization combination becomes unobservable. For \(D\) sites, measurement-space residual dimension is \(D-r\), and polarization-space ambiguity dimension is \(p-r\). They answer different questions.

**When additional measurements help.** Independent per-bin waveforms make the stacked response block diagonal; with invertible two-site blocks, adding bins adds exactly as many nuisance parameters as observations. Correlations in known positive-definite noise change the metric without changing this counting argument. A prescribed polarization relation \(h_\times=\kappa h_+\) fixes a one-dimensional span at each bin. An unknown shared \(\kappa\), smooth waveform family or sparse joint dictionary can link bins and may lower joint model dimension. A freely varying \(\kappa_k\) can restore saturation. Establish the admissible set, parameter degeneracies and search calibration for each proposal. A finite Gaussian prior on \(h\) yields covariance \(C+F\Sigma_hF^H\) and can distinguish skies through a *prior predictive* density. That ranking depends on the population prior; it does not supply a new instrument.

**Evidence.** II.B at Eq. (19), p. 4, and II.D before Eq. (26), p. 6 discuss rank and fitting two detector values. The arbitrary-rank counts, stacked-bin argument and marginal covariance follow independently by rank-nullity and linear covariance propagation. Unit tests reproduce full rank, aligned, zero response, and singular-value truncation. No population prior is fitted. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

**Burst ranking control.** If the two-site response has full row rank in every retained frequency bin, subtracting null energy leaves the coherent energy unchanged in every time–frequency tile. Maximizing over the same tiles must then give identical event scores and threshold decisions. A third site with rank two supplies one complex residual dimension. For a single-site disturbance and diagonal whitening, the fraction of total power in that residual is the squared magnitude of the corresponding entry of the unit null vector. It can vary greatly between sites. In the fixed-direction COHORT-002 synthetic example the Hanford and Livingston fractions are 0.069 and 0.608 under the specified unequal noise levels. Inferring glitch rejection or signal efficiency from these fractions requires a measured background and paired injections.

## What restores identifiability across bins?

Stack K independent complex bins from the same two operating sites. If the two-component waveform at each frequency is free and each response block is invertible, the block-diagonal signal matrix has rank 2K in an ambient space of dimension 2K. Observing a longer transient by itself does not restore a null direction. Now impose a shared complex amplitude vector b, with known frequency-dependent basis blocks H_k such that h_k=H_k b. The stacked model has rank at most dim(b). A null residual becomes possible whenever that rank is smaller than the observed dimension. This gain depends entirely on the inter-bin waveform restriction. A physical helicity relation, a smoothness penalty and an exact low-rank basis make different predictions. In particular a finite quadratic penalty with full support changes the fitted residual but still gives positive prior support to every detector vector.

A noiseless glitch vector g lying in the structured column space still has a signal representation. A stochastic hypothesis comparison needs laws as well as support. For example, take F=I₂ and place the same independent complex Gaussian law on the two latent amplitudes in both a nominal signal and a detector-local glitch model. After identical noise convolution the observable laws are exactly equal. No test can have power above its size against that alternative. Change the signal prior to perfectly linked amplitudes and the two laws can differ even though the original unrestricted least-squares projector remained I₂. One can then use amplitude or phase consistency under that prior. The price is population dependence, which a likelihood ratio or sensitivity claim must retain.

For any proposed waveform constraint, first count the rank of the *stacked* physical measurements. Then try to generate the same complete observation under both hypotheses, and state whether equality concerns supports, particular mean parameters, or entire probability laws. A large condition number diagnoses instability of inference in the retained coordinates and cannot alone establish one of these stronger equal-law claims. These are analytical extensions; the earlier numerical grade applies to its documented fixed network fixture.
