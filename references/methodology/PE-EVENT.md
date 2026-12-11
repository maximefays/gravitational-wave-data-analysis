---
id: PE-EVENT
title: Infer compact-binary source parameters for a candidate
sources: [PAPER-GWTC2-O3A]
supporting_sources: [DOC-GWOSC-GWTC2]
concepts: [BAYES-ONSOURCE-001, BAYES-INTNUIS-001, BAYES-PPC-001]
---
# Infer compact-binary source parameters for a candidate

**Input and objective.** Start with a candidate time and a specified network, calibrated data, model of the noise, calibration uncertainty, signal hypotheses and priors. Infer masses, spins, distance and sky position conditional on those inputs. Carry the search significance separately. GWTC-2 supplies per-event settings, waveform analyses and a public posterior release. [GWTC-2 v3, §§III D, V, VII, Appendix A, Tables III, V and VIII](https://arxiv.org/pdf/2010.14527v3)

1. Inspect detector state and nearby time–frequency structure. Choose a segment long enough for the waveform from the analysis cutoff and for conditioning transients. Record PSD source and estimation method, the sample rate and the band in each detector. GWTC-2 typically started at 20 Hz. Table V records event-specific glitch subtraction and restrictions on frequency or usable data. Compare mitigation residuals, lost signal bandwidth and the inference before adopting a cut. [On-source PSD inference](../BAYES-ONSOURCE-001.md)
2. Specify the projected strain, noise-weighted residual likelihood in each detector, calibration nuisance model, frequency integration limits and prior measure. Report mass frame, redshift/cosmology used for source-frame quantities, spin convention and reference frequency. Record whether priors are isotropic in direction, uniform in a coordinate or weighted by a volume element. Document the physical effects represented by each waveform and its validity range. [GWTC-2 v3, §V, Eq. (5) and Table III](https://arxiv.org/pdf/2010.14527v3)
3. Retain the posterior samples with waveform and sampler labels. Assess convergence by independent runs or sampler diagnostics appropriate to the method, weights/effective sample sizes where relevant and stability of reported quantiles. Compare posteriors across plausible data treatments and waveform models. In GWTC-2 sets of models with comparable physics received equal sample weights when combined. Evidence-weighted model averaging uses a different model probability. [Nuisance marginalization](../BAYES-INTNUIS-001.md)
4. Examine discrepancies in individual parameters and in reconstructed strain. Appendix A Fig. 13 compares one-dimensional posteriors using Jensen–Shannon divergence. Figs. 16–17 compare reconstructions and on/off-source agreement. A satisfactory fit under one model alone cannot identify unmodelled waveform systematics. [Posterior predictive checks](../BAYES-PPC-001.md)

**Report.** Give the median and stated credible interval or credible sky area, prior, waveform family and data release. Label joint contours separately from one-dimensional intervals. Include individual model posteriors wherever a combined estimate obscures physical differences, and distinguish prior sensitivity, model spread, calibration uncertainty and sampling error. Fig. 6 and Table VI illustrate the presentation. For numerical entries use the corrected journal Table VI. The publisher records conversion corrections in September 2021 and April 2022. GWOSC identifies the deprecated first posterior release and the O3a reanalysis. [Publisher corrections](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.11.021053) · [GWOSC release notes](https://gwosc.org/GWTC-2/)

## Related references

- [BAYES-ONSOURCE-001](../BAYES-ONSOURCE-001.md)
- [BAYES-INTNUIS-001](../BAYES-INTNUIS-001.md)
- [BAYES-PPC-001](../BAYES-PPC-001.md)
- [GWTC-2 Data Release Documentation](https://gwosc.org/GWTC-2/) · Page snapshot on retrieval date
