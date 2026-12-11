---
id: "NOISE-BODY-001"
title: "Newtonian acceleration from compressional and shear displacement"
domain: "noise-subtraction"
status: "analytically reviewed"
summary: "Predict the gravitational acceleration of an underground test mass from a mixture of seismic modes and expose a zero-correlation geometry."
aliases: ["body waves", "Newtonian noise", "cavity wall", "compressional and shear mixture"]
prerequisites: ["NOISE-WIENER-001"]
related_concepts: ["ET-SEISMIC-001", "NOISE-PSARRAY-001"]
sources: ["PAPER-BADARACCO-2019"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Newtonian acceleration from compressional and shear displacement

Consider a free test mass centered in a small spherical underground cavity in homogeneous material of density \(\rho_0\). For P- and S-wave displacements \(\xi_P,\xi_S\) in meters, and cavity radius small relative to both wavelengths, the source derives \(\delta a=K(2\xi_P-\xi_S)\), \(K=4\pi G\rho_0/3\) with units s⁻². Compressional motion changes bulk density through its divergence; both types of motion also displace the cavity boundary. An S wave in a homogeneous bulk has zero divergence but can contribute gravitational noise through this boundary. The coefficients depend on the assumed cavity geometry; the formula is not a universal conversion from ground motion to strain.

For one fixed component, let P and S have independent PSDs \(pS_\xi\) and \((1-p)S_\xi\). The target acceleration has PSD \(K^2(1+3p)S_\xi\), but an ideal colocated displacement witness \(w=\xi_P+\xi_S\) has acceleration cross spectrum \(K(3p-1)S_\xi\). Its squared coherence is \((3p-1)^2/(1+3p)\). At \(p=1/3\), the acceleration PSD is finite yet the witness carries zero **linear** predictive coherence. Increasing witness sensitivity at this position cannot reduce the residual. Pure P and pure S give perfect coherence of opposite transfer sign. Under Gaussian independent components zero covariance also implies independence of these two linear combinations; outside that model nonlinear prediction requires a separate argument.

Finite sensor offsets and multiple orientations sample the different spatial propagation of P and S, allowing partial separation. Correlated P/S components or local scattering invalidate the simple mixture. For differential arm strain at frequency \(f\), acceleration converts to displacement with a free-mass response \(-1/(2\pi f)^2\) in the appropriate band, followed by differences between test masses and division by arm length. Computing a complete Michelson PSD requires the between-mass CSDs and their phases. A residual forecast for one mass is insufficient. [Badaracco & Harms, v1, Sec. 2, Eqs. (7)–(9)](https://arxiv.org/pdf/1903.07936v1)

## Analysis workflows

- [Design and evaluate a seismic witness array for Newtonian noise](methodology/NOISE-NEWTONIAN.md)
