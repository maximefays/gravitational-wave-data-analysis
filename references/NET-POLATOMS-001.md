---
id: "NET-POLATOMS-001"
title: "Shared-support polarization wavelets and the ellipticity restriction"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Linking atom supports preserves a common morphology while allowing frequency-dependent polarization ratios; observational discrimination depends on the network metric."
aliases: ["relaxed polarization", "BayesWave elliptical polarization", "shared wavelet support"]
prerequisites: ["NET-CONSTRAINT-001", "NET-RANK-001"]
related_concepts: ["NET-STOKESGRAM-001", "BAYES-ATOMVOLUME-001"]
sources: ["PAPER-LEE-STOKES-2025"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Shared-support polarization wavelets and the ellipticity restriction

At fixed sky and positive frequency write h=(h̃₊,h̃×)ᵀ and x=R h+n in whitened detector coordinates, including delays in R. The elliptical model E admits a polarization basis in which h̃×=iε h̃₊ across all frequencies, with the negative frequencies fixed by reality. A single physical basis rotation and a single ellipticity are shared across the event. In model R each wavelet retains common central time, frequency and quality factor across the two polarizations, but carries distinct amplitude and phase pairs. An unobservable choice of polarization basis can be fixed in R. For N atoms the source counts 5N+4 parameters in E versus 7N+2 in R, including sky. These are counts of coordinates, not guarantees of posterior concentration. For one analytic narrow-band atom, the two real quadrature vectors in polarization space define an ellipse after rotation and choice of phase origin; the equal count at N=1 is thus intelligible.

For resolved atoms with coefficient vectors aₙ∈ℂ² in a common sky basis, E implies aₙ is proportional to one common complex polarization vector. Therefore any nonzero 2×2 minor formed by two columns certifies departure in the source plane. This condition is invariant under invertible basis rotations. Distinct supports with vectors (1,0) and (0,1) violate it, although each atom alone is linearly polarized. With a rank-one response that only sees h̃₊, the second is invisible. In general the mismatch available to distinguish R from E is the squared network distance inf_E Σ‖Rₖ(hₖ−h_E,ₖ)‖². Near a weak singular direction this can be small for a large source-plane deviation. The real coordinates of the data and the waveform priors further affect the evidence.

The shared support in R is a modeling prior. Pairing arbitrary new weak atoms at each polarization and increasing N changes the evidence through count and coefficient priors. An elliptical posterior preference establishes a relative fit/volume trade-off in those models. It cannot alone identify the physical absence of precession or higher modes. [Lee et al., §§II.A–B and IV, Eqs. (3)–(7)](https://arxiv.org/abs/2503.08050v1)
