---
id: ET-SEISMIC-001
title: Propagating seismic cross spectra to an Einstein Telescope background estimate
domain: future-detectors
status: verified
summary: Convert a measured displacement cross spectrum to a strain bias with the transfer functions, phase and baseline normalization of the proposed detector.
aliases: [correlated Newtonian noise, ET seismic budget, body waves, displacement cross spectrum]
prerequisites: [SGWB-ORF-001, SGWB-SCORE-001]
related_concepts: [NOISE-WIENER-001]
sources: [PAPER-JANSSENS-2022]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Propagating seismic cross spectra to an Einstein Telescope background estimate

For one fixed baseline and positive frequency \(f\), let \(S^\xi_{12}\) be the one-sided displacement cross spectrum in m²/Hz, conjugating the second site. If local transfer functions \(H_j(f)\) convert displacement into strain at the two readouts, the environmental strain cross spectrum is \(H_1 S^\xi_{12}H_2^*\). Divide the real part by the signed overlap function and the adopted reference strain PSD per unit stochastic-background amplitude to obtain the bias of that normalized cross-correlation statistic. This assumes a nonzero overlap and the same sky/PSD conventions as the template. Unsigned coupling budgets bound contamination by \(|H_1|\,|H_2|\,|S^\xi_{12}|\). Equal magnitudes at both sites give a square-root limit on the allowed individual transfer. For several coupled ground-motion axes use the transfer row vectors and full matrix of cross spectra.

An imaginary seismic cross spectrum illustrates what the magnitude leaves undetermined. With normalized \(S^\xi_{12}=0.6i,\ H_1=1\), setting \(H_2\) equal to \(1,i,-i\) gives real strain cross power \(0,0.6,-0.6\), respectively. VAL-GLITCH-NOISE-001 tests these three predictions with proper complex Gaussian draws. This is a phase-sensitive fixture, independent of the station records.

For a separate **gravity** coupling, Janssens et al. use the small-cavity one-mass body-wave model
\[
 S^{h}_{\rm body}=(4\pi G\rho/3)^2(1+3p)S^\xi_x
              /\!\left[L^2(2\pi f)^4\right],
\]
where \(p\) is the compressional-wave fraction, \(\rho\) is bulk density and \(L\) is arm length. Acceleration changes with mass density and seismic displacement. Converting acceleration to free-mass displacement contributes the fourth inverse frequency power to the spectrum. For a fixed displacement spectrum, doubling frequency divides predicted strain power by 16. The paper inserts measured cross-spectral amplitudes and a conservative factor of five for potentially coupled mirror pairs. Different phases, orientations, geology and correlations between mirrors require a site-specific propagation model. Suspension transfer constrains mechanical coupling; direct gravitational coupling already enters the expression above. The published forecast uses seismic records at Terziet and Homestake and a projected ET response. [Janssens et al., arXiv v2, §§II–V, Eqs. (6), (8)–(12)](https://arxiv.org/abs/2206.06809v2)
