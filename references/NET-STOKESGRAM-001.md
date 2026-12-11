---
id: "NET-STOKESGRAM-001"
title: "Polarization coherency and the order of Stokes averaging"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Rank of the two-polarization coherency matrix distinguishes per-frequency deterministic polarization from spectral or posterior mixtures."
aliases: ["Stokes parameters", "polarization coherency", "fractional circular polarization"]
prerequisites: ["NET-POLATOMS-001"]
related_concepts: ["NET-HELICITY-001", "NET-RANK-001"]
sources: ["PAPER-LEE-STOKES-2025"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Polarization coherency and the order of Stokes averaging

For one deterministic complex Fourier pair h=(a,b)ᵀ, let J=h hᴴ. Use the source convention I=J₁₁+J₂₂, Q=J₁₁−J₂₂, U=2 Re J₁₂ and V=−2 Im J₁₂. Thus b=iεa gives V=2ε|a|²; reversing the Fourier phase, polarization axes or handedness convention can change the sign. With time-scaled Fourier amplitudes these quantities have units strain² s²; positive bin integration weights convert them to a band-integrated measure. Fractions use the same weighting and are dimensionless only for positive denominator. Expanding det J yields I²−Q²−U²−V²=4 det J. One nonzero deterministic pair has rank one, hence equality, for any pair a,b, including a nonelliptical burst evaluated at one frequency. Total fractional polarization at one bin by itself cannot diagnose a constant ellipse across bins. [Lee et al., §V.A–B, Eqs. (15)–(21)](https://arxiv.org/abs/2503.08050v1)

For J̄=Σwₖhₖhₖᴴ with nonnegative weights, det J̄≥0. Equality for positive total intensity holds exactly when every positive-weight nonzero polarization vector is proportional. Equal-weight bins h₁=(1,i), h₂=(1,−i) are individually fully circular with opposite signed V. Their sum has Q=U=V=0 and positive I; averaging |V|/I would instead give one. Energy-weighted net handedness and typical absolute circular fraction are distinct observables. The same convexity issue arises when sampling a waveform posterior: Stokes parameters of the posterior mean waveform, posterior means of Stokes parameters, and quantiles of per-draw fractions each target a different functional.

At fixed response a rank-deficient network leaves the cross component unmeasured in a suitable basis; many physically different J produce the same detector prediction RJRᴴ. Reporting a narrow interval requires tracing the polarization prior, the conditioning of R, frequency integration and the treatment of nearly zero I. Proposed use as a nonellipticity test also needs a noise-null distribution for the fitted nonlinear statistic.
