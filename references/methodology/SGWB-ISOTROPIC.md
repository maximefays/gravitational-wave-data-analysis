---
id: SGWB-ISOTROPIC
title: Estimate an isotropic stochastic background across baselines
sources: [PAPER-LVK-ISOTROPIC-O3]
supporting_sources: [SUPP-ISOTROPIC-O3]
concepts: [SGWB-ORF-001, SGWB-MARG-001, SGWB-MAP-001]
---
# Estimate an isotropic stochastic background across baselines

**Measurement.** Specify the sky and polarization model, reference frequency, Hubble constant and spectral shape for the dimensionless energy density per logarithmic frequency. A baseline measures correlated strain. Locally uncorrelated detector noise averages down, while correlated noise can bias the answer. Detector separation and arm orientations enter through the overlap reduction function. [O3 isotropic search v1, §II, Eqs. (1)–(8)](https://arxiv.org/pdf/2101.12130v1) · [Overlap reduction](../SGWB-ORF-001.md)

1. Select calibrated coincident data by baseline. Document quality cuts, gating, lost time and hardware injection treatment. O3 used 192 s Hann-windowed segments with 50% overlap and coarse-grained to 1/32 Hz. List time masks and frequency notches separately. A gap changes availability and weights for its baseline. Overlap changes the sampling covariance. [O3 v1, §III A–C and Fig. 1](https://arxiv.org/pdf/2101.12130v1)
2. Estimate cross spectra from the detector pairs and estimate the noise PSDs used in their variances. Project onto the model spectrum and overlap response. Weight per-frequency and per-baseline estimates by their uncertainties with the stated covariance assumptions. Inspect narrowband contributions, sensitivity weights, comparison between baselines and cumulative frequency support. Report negative noise-dominated point estimates as measured. Table I gives the one-standard-deviation errors and frequency range accounting for 99% of sensitivity for each power law.
3. Investigate spectral lines, intersite coherence and correlated magnetic fields. Compare magnetometer cross spectra propagated through uncertain site couplings with the target sensitivity. The O3 paper distinguishes a budget for magnetic contamination from joint inference with a correlated magnetic term. Track uncertainty in the coupling and calibration. [O3 v1, §§III D and IV C](https://arxiv.org/pdf/2101.12130v1) · [Marginalization over a correlated component](../SGWB-MARG-001.md)
4. Combine run-specific likelihood contributions under a common spectral parameterization. Carry shared and run-specific calibration nuisance parameters through the joint likelihood, with the appropriate correlations. Report point estimate and uncertainty, reference frequency, assumed slope or slope prior and amplitude prior. A 95% posterior upper limit is a quantile conditional on that prior. For a flat spectrum, O1–O3 Table II gives 5.8 × 10⁻⁹ with the bounded log-uniform prior and 1.7 × 10⁻⁸ with the uniform-amplitude prior. The difference matters even when both use the same cross spectra. [O3 v1, §IV A, Tables I–II and Fig. 4](https://arxiv.org/pdf/2101.12130v1)

**Outputs and alternatives.** Release masks, baseline spectra and variances, integration band, assumed spectral shape, posterior or likelihood and systematic-error model. The O3 data-product index identifies the companion release. A directional or polarized search changes the response and parameter space; document any map regularization, resolution and covariance separately. [O3 data products](https://dcc.ligo.org/LIGO-G2001287-v5/public) · [Directional map inversion](../SGWB-MAP-001.md)

## Related references

- [SGWB-ORF-001](../SGWB-ORF-001.md)
- [SGWB-MARG-001](../SGWB-MARG-001.md)
- [SGWB-MAP-001](../SGWB-MAP-001.md)
- [O3 isotropic background data products](https://dcc.ligo.org/LIGO-G2001287-v5/public) · DCC LIGO-G2001287-v5
