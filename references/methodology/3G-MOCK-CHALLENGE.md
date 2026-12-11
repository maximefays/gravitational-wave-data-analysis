---
id: 3G-MOCK-CHALLENGE
title: Review a third-generation detector sensitivity claim
sources: [PAPER-REGIMBAU-ET-MDC]
concepts: [ET-NULLPSD-001, NET-NULL-001, BURST-SLIDES-001]
---
# Review a third-generation detector sensitivity claim

**Scope.** Regimbau et al. studied a *proposed* triangular Einstein Telescope (ET) with synthetic noise and cosmological binary neutron stars. Read their recovery and residual curves as results of a specified mock data challenge (MDC). The detector design curve, analysis bandwidth, astrophysical rate and assumptions about noise correlation are inputs to the claim. [Regimbau et al. v2, §§II–IV and Figs. 1, 3](https://arxiv.org/pdf/1201.3563v2)

1. Identify site geometry, individual arm response, channel calibration, noise spectra and cross spectra, source population and redshift distribution. Distinguish design sensitivity from the actual lower cutoff in the search. In this challenge the ihope CBC analysis filtered from 25 Hz for computational reasons. The study distinguishes its recovery from an idealized SNR threshold incorporating lower frequencies. [§IV B and Fig. 7](https://arxiv.org/pdf/1201.3563v2)
2. For the co-located equilateral layout in the long-wavelength response model the three detector responses sum to zero. Form the specified null combination only under its geometric/calibration assumptions. The null auto-spectrum includes a sum of auto terms and cross terms. One third of the summed-channel PSD estimates the mean individual noise PSD under uncorrelated noise in the assumed geometry. A single null combination cannot identify an unrestricted noise covariance. [§IV A, Fig. 5](https://arxiv.org/pdf/1201.3563v2) · [ET noise identifiability](../ET-NULLPSD-001.md) · [Network null space](../NET-NULL-001.md)
3. Trace triggers through clustering, double/triple coincidence, rank and truth matching. State which injections are eligible, how ambiguous matches are resolved, and whether association uses parameters as well as time. In §IV B the window was ±30 ms about coalescence. The lower-redshift injection won a multiple match. Higher source density increases chance associations and contaminates time-shifted backgrounds with genuine single-detector signal triggers. A noise-only FAR for an operating instrument cannot be read from truth labels in a challenge. [§IV B, Fig. 6](https://arxiv.org/pdf/1201.3563v2) · [Dependence in time slides](../BURST-SLIDES-001.md)
4. Report recovery versus redshift and intrinsic parameters with the chosen cutoffs and ranking, residual PSD against instrumental and foreground predictions, and parameter recovery in detector/source frames. Fig. 7 compares ideal and recovered efficiency and gives mass errors. The paper’s 850 unmatched events among 36,774 retained candidates is an observed fraction of retained challenge events. For comparisons reserve the term search FAP for a probability of one or more noise exceedances over a specified observing experiment.

**Transfer.** When reviewing a new 3G study, separate design assumptions from choices about source separation and noise estimation. Ask whether overlapping subthreshold sources, imperfect subtraction, shared environmental noise, broken symmetry or time-varying antenna response lie inside its validation. Designs with different geometries need their own response and null-space analysis. State when the truth catalog allowed controls unavailable with observational data. [Regimbau et al. v2, §§IV–VI](https://arxiv.org/pdf/1201.3563v2)

## Related references

- [ET-NULLPSD-001](../ET-NULLPSD-001.md)
- [NET-NULL-001](../NET-NULL-001.md)
- [BURST-SLIDES-001](../BURST-SLIDES-001.md)
