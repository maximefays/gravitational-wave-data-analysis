---
id: BAYES-GLITCH-001
title: Evidence for a coherent transient against independent detector glitches
domain: bayesian-inference
status: verified
summary: Compare prior-predictive densities for a shared waveform and site-specific waveforms, including cases with zero geometric null energy.
aliases: [BayesWave, signal versus glitch odds, coherent burst evidence]
prerequisites: [BAYES-EVID-001, NET-PROJ-001]
related_concepts: [NET-NULL-001, BURST-VETO-001]
sources: [PAPER-CORNISH-LITTENBERG-2015]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Evidence for a coherent transient against independent detector glitches

A coherent model shares sky position, timing and waveform structure across detectors. A glitch model can spend independent parameters at each site. A large likelihood for a coherent fit establishes that the data can be fitted. Model odds require averaging the likelihood over the parameters and model dimensions allowed by each prior. With two detectors and two independent, freely fitted polarization amplitudes, a response of rank two can give zero null energy for every pair of observations. Additional timing, polarization or morphology constraints change the model.

For an exact fixed-design example, take two real unit-noise matched-filter outputs \(d\) at one predetermined time and shape. Let a signed scalar amplitude have prior \(a\sim N(0,v)\). The coherent hypothesis predicts the same amplitude at each site. The glitch hypothesis draws independent amplitudes with the same per-site prior. Their predictive covariances are \(C_S=I+v\mathbf1\mathbf1^T\) and \(C_G=(1+v)I\). Integration of the two normalized likelihoods gives
\[
 \log B_{S/G}=\tfrac12\log(|C_G|/|C_S|)
       +\tfrac12 d^T(C_G^{-1}-C_S^{-1})d .
\]
This construction holds the individual detector marginal distributions fixed. The determinant accounts for the change in prior-predictive volume. The quadratic assigns different weights along the common and differential directions. At \(v=4\), \(d=(3,3)\) and \(d=(3,-3)\) give log factors \(1.3108\) and \(-6.6892\). Both have zero geometric null energy under an unrestricted identity response. Integrating the amplitudes by quadrature in VAL-GLITCH-NOISE-001 reproduces the two factors. The likelihoods use unitless whitened real coordinates and natural logs. Multiply the Bayes factor by prior model odds for posterior odds.

The source represents signals by geocentric Morlet–Gabor wavelets projected to all detectors and glitches by detector-specific wavelets. Wavelet count, placement, amplitude priors, noise spectrum, sky and ellipticity all affect the evidence. The fixed-amplitude example isolates one effect of coherence. To assign a false-alarm probability to an operational threshold, measure it over noise observations using the full selection and prior choices. [Cornish & Littenberg, arXiv v3, §§3–6](https://arxiv.org/abs/1410.3835v3)
