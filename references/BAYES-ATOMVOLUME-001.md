---
id: "BAYES-ATOMVOLUME-001"
title: "Resolved wavelet volume in coherent and independent glitch evidence"
domain: "bayesian-inference"
status: "analytically reviewed"
summary: "The coefficient of log network SNR counts locally measured atom parameters, conditional on a common fitted dimension and comparable maximum likelihoods."
aliases: ["BayesWave complexity scaling", "Laplace Fisher wavelet volume"]
prerequisites: ["BAYES-GLITCH-001", "BAYES-EVID-001"]
related_concepts: ["BURST-TRIGGERROC-001", "BAYES-DIMENSION-001"]
sources: ["PAPER-LEE-NETWORK-2021"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Resolved wavelet volume in coherent and independent glitch evidence

Suppose a geocentric burst is described by N sine-Gaussian atoms and projects to D detectors. A single time-domain atom has arrival time (s), central frequency (Hz), dimensionless quality factor, log amplitude relative to a strain scale, and phase (radians). At fixed model dimension, a normalized parameter prior π and an isolated interior likelihood peak give Z ≈ Lmax π(θ̂)(2π)^(k/2)/√det Γ, where Γ is the local negative log-likelihood Hessian. The density times volume is dimensionless in any smooth nonsingular coordinates. If all five intrinsic derivatives are measurable and scale with the atom amplitude in these coordinates, Γ scales as ρ² and a single posterior volume scales as ρ⁻⁵. In a raw amplitude coordinate the Jacobian of the prior changes as well. A flat prior in one amplitude coordinate need not reproduce scaling obtained for another.

If both models fit equally well with N resolved weakly overlapping atoms, S measures N sets of intrinsic parameters at network SNR per atom ρₙ, while G measures N sets at each of D sites at ρᵢₙ. The intrinsic log-volume contribution to log(Z_S/Z_G) contains 5Σₙ(Σᵢ log ρᵢₙ − log ρₙ) plus shape, count and prior terms. For approximately balanced sensitivity and equal-power atoms, ρₙ≈ρ_net/√N and ρᵢₙ≈ρ_net/√(DN). This gives 5N(D−1)log(ρ_net/√N) − (5ND/2)log D before including priors and global sky/polarization volume. The explicit expression explains both the frequently quoted scaling and why detector count alone is insufficient. Mixtures over dimensions still require dimension averaging. [Lee et al., Eqs. (23)–(26) and Appendices A–B](https://arxiv.org/abs/2102.10816v1)

At a blind site the likelihood for a local glitch can be nearly flat across the allowed amplitudes. Direct integration then returns a prior mass of order unity. Extrapolating log ρᵢₙ to minus infinity produces a spurious infinite penalty. Unresolved pairs, label permutations, different preferred atom counts and a large gain in maximum likelihood for G likewise invalidate the estimate. A large value for one candidate implies neither a background quantile nor the population-averaged efficiency.
