---
id: BAYES-JOINTGLITCH-001
title: Inferring a signal in the presence of an overlapping glitch
domain: bayesian-inference
status: source-grounded
summary: Separate network-constrained signal structure from site-local transient structure in a joint model and propagate the uncertainty of glitch removal.
aliases: [BayesWave, simultaneous signal and glitch, glitch subtraction, overlapping transient, waveform degeneracy]
prerequisites: [BAYES-GLITCH-001, NET-RECON-001]
related_concepts: [BURST-CONSISTENCY-001, LISA-OVERLAP-001]
sources: [PAPER-CHATZIIOANNOU-2021, PAPER-CORNISH-LITTENBERG-2015]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Inferring a signal in the presence of an overlapping glitch

Write \(d_I=R_I(\Omega)h(\theta)+g_I(\gamma_I)+n_I\) in strain. The astrophysical waveform and sky determine a common network pattern with site-specific responses and delays. Each instrument can carry an additional local glitch. The original BayesWave represents coherent bursts and glitches by different transdimensional wavelet models. Chatziioannou et al. add a coherent compact-binary *template* to a fit with independent site wavelet sums and a variable noise spectrum. The signal prior is substantially more restrictive for the template extension. In either construction a transient consistent with both components can change the signal posterior when they are fitted simultaneously. [Cornish & Littenberg, §§3–5](https://arxiv.org/abs/1410.3835v3) · [Chatziioannou et al., §II](https://arxiv.org/abs/2101.01200v2)

For fixed known Gaussian covariance, the joint log likelihood contains \(-\tfrac12\|d-Rh-g\|_{C^{-1}}^2\) in real coordinates. For a fitted noise model include the normalization. The signal posterior averages over the local waveform, wavelet count and noise parameters. A single fitted glitch-subtracted stream conditions on one decomposition. For example, take \(d=sa+ub+n\) in whitened real network data with unit vectors \(s,u\) and fixed shapes. The Gram matrix for unknown amplitudes is \(\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right)\), \(r=s^Tu\). In the flat-prior, full-rank linear model the variance for \(a\) after fitting \(b\) is \(1/(1-r^2)\). Freezing the glitch amplitude at a point estimate gives conditional variance one. At \(|r|=1\) the likelihood alone identifies only a combination of amplitudes. Additional clean detector response outside the one-site glitch subspace reduces this degeneracy. If the true source has power beyond the assumed template or wavelet family, the glitch model can absorb it.

Conditional block updates alternate between waveform, glitch and spectrum while keeping the other current draws fixed. Mixing matters when the components overlap. A residual spectrogram that looks clean after subtracting both can occur for multiple allocations. Inspect the joint posterior and coherence at individual sites. Propagate paired component samples for reconstruction or report the sensitivity of downstream inference to glitch draws. A posterior conditional on a selected event is different from a search-level significance. [Chatziioannou et al., §§II–III and Figs. 2–5](https://arxiv.org/abs/2101.01200v2)

The source tests real O2 glitches with simulated compact-binary signals near them. The projection example above is an independently derived limiting case. Broad unmodelled reconstructions, a correlated environmental transient and a source visible at effectively one site each require new priors or evidence before assigning a component to the source.

## Analysis workflows

- [Select observing time, characterize glitches and validate data-quality cuts](methodology/DETECTOR-SEGMENTS.md)
