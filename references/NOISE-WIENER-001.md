---
id: NOISE-WIENER-001
title: Predicting residual Newtonian noise from witness geometry
domain: noise-subtraction
status: verified
summary: Compute a witness array's residual target power from the witness and target
  cross spectra, sensor self-noise and the direction being measured.
aliases:
- Wiener subtraction
- seismic sensor array
- Rayleigh waves
- multiple coherence
prerequisites:
- DSP-PSD-001
related_concepts:
- ET-SEISMIC-001
- NET-RANK-001
- NOISE-WITNESS-001
- NOISE-MARGINALSENSOR-001
- ET-NULLPSD-001
sources:
- PAPER-HARMS-2019
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: true
  real_data_tested: false
---

# Predicting residual Newtonian noise from witness geometry

At a fixed frequency let \(s\) be the column of witness Fourier coefficients and \(n\) the environmental target. Use the same one-sided spectral normalization for their Hermitian covariance \(C_{ss}\), target power \(C_{nn}>0\) and cross vector \(c=E[s n^*]\) in those units. For predictor \(w^\dagger s\) the residual power is \(C_{nn}-2\operatorname{Re}(w^\dagger c)+w^\dagger C_{ss}w\). Solving \(C_{ss}w=c\) with a positive-definite witness covariance gives residual power fraction \(R=1-c^\dagger C_{ss}^{-1}c/C_{nn}\). The joint spectral matrix being positive semidefinite enforces \(0\le R\le1\). Its square root is the residual amplitude fraction. A strong witness auto spectrum gives little cancellation if its target cross spectrum vanishes. Redundant witnesses require a supported-mode solve or regularization, with the achieved residual evaluated at the actual weights.

For the 2019 review's homogeneous isotropic monochromatic Rayleigh field, let sensor positions relative to a single test mass be \(\mathbf r_j\), \(k=2\pi/\lambda\), and \(\phi_j\) be the angle from its horizontal acceleration axis. Vertical displacement witnesses have normalized cross matrix \(J_0(k|\mathbf r_i-\mathbf r_j|)+\delta_{ij}/\sigma_i^2\) for independent sensor self-noise and amplitude SNR \(\sigma_i\). The cross vector after normalizing target and witness field power to unity is \(\sqrt{2}\cos\phi_j J_1(k|\mathbf r_j|)\). It comes from averaging plane-wave phases with the directional acceleration response. The dipolar kernel gives zero at the origin and perpendicular to the acceleration axis. Opposite sides of the test mass have opposite target cross-spectrum signs.

At positions \(+0.30\lambda\) and \(-0.28\lambda\) along the acceleration axis and \(\sigma=10\), angular quadrature yields \(R=0.33047\) with the first witness and \(0.03944\) with both. Solving with the Bessel covariance gives the same values. Harms (2019), p. 105, gives 0.38 and 0.09 in the paragraph following Eq. (205); the quoted values remain unreproduced at the stated settings. Actual finite-data subtraction additionally depends on calibration, rank selection, transfer drift and witness response to the desired signal. Use disjoint estimates and measurements of residual power and signal transfer to assess those effects. [Harms, 2019 journal revision, §7.1.2, Eqs. (202)–(205)](https://doi.org/10.1007/s41114-019-0022-2)

## Residual power, sensitivity and lost signal transfer

At one frequency use a column w of witness measurements and an estimated target d. If the signal-free population cross spectra are Cww, Cwd=E[w d*] and Sdd, the unconstrained linear coefficient minimizing E|d−aᴴw|² is a=Cww⁻¹Cwd for nonsingular Cww. The fractional noise power left is (Sdd−CwdᴴCww⁻¹Cwd)/Sdd. This is a Schur complement and lies between zero and one for a valid joint covariance. In a Gaussian model the same linear conditional mean can be obtained by conditioning a joint process. A finite-sample matrix with tiny eigenvalues can make fitted improvements poorly estimated; optimizing and evaluating the same residual does not determine held-out sensitivity.

Suppose a physical waveform amplitude b appears as d=d_noise+b h_d and w=w_noise+b h_w. With a fixed subtraction trained independently on signal-free data, the residual response is h_eff=h_d−aᴴh_w. At a known frequency and phase the signal-to-noise power after subtraction is proportional to |h_eff|²/S_res. A reduction in S_res alone is therefore insufficient. In the limiting one-witness model let true signal transfer equal the fitted instrumental transfer, h_d=a* h_w. Even a very small positive residual noise floor then carries zero signal response. If witnesses are demonstrably insensitive to the astrophysical perturbation, h_w=0, the response term is preserved in this linear model. An astrophysical safety statement must support that assumption over the signal band and active sensors.

For a stochastic cross-correlation measurement a further distinction matters: independent reductions in the two auto spectra can leave a residual common cross spectrum that biases the mean. Propagate both complex transfer functions through the cross covariance, including their phases. NOISE-WITNESS-001 and ET-NULLPSD-001 describe separate ambiguity mechanisms. The formula above is an analytical sensitivity criterion; the existing numerical grade remains attached to the saved homogeneous-field study.

## Analysis workflows

- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Select witnesses and validate subtraction from calibrated strain](methodology/NOISE-SUBTRACTION.md)
