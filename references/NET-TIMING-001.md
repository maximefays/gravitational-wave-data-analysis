---
id: "NET-TIMING-001"
title: "Arrival-time information after profiling unknown phase"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Compute timing precision from normalized noise-weighted bandwidth and identify when a timing estimate ceases to be local."
aliases: ["timing accuracy", "effective bandwidth", "phase-time degeneracy"]
prerequisites: ["PE-FISHER-001", "STAT-MATCH-001"]
related_concepts: ["NET-TRIANG-001", "DET-PHASEBIAS-001"]
sources: ["PAPER-FAIRHURST-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Arrival-time information after profiling unknown phase

For a specified real waveform shape with positive-frequency template \(\tilde h\), unknown constant phase and arrival \(t_0\) enter as \(e^{i\phi_0-2\pi ift_0}\). Put \(\rho^2=4\int|\tilde h|^2/S_n\,df\) and normalize the frequency weight \(w=4|\tilde h|^2/(S_n\rho^2)\) so \(\int w\,df=1\). With known stationary Gaussian PSD, a local perturbation gives half the squared mismatch norm \(\rho^2 E_w[(\delta\phi-2\pi f\delta t)^2]/2\). Minimizing over phase gives \(\delta\phi=2\pi E_w[f]\delta t\) and profiled curvature \(\Gamma_{tt\mid\phi}=4\pi^2\rho^2\operatorname{Var}_w f\). Its inverse square root \(\sigma_t\simeq1/(2\pi\rho\sigma_f)\) is the high-SNR single-mode standard error in seconds. If phase is externally fixed, the second moment stays in place of the variance. In the source derivation the shape entering the moments is normalized. Using the full waveform without division by \(\rho^2\) spoils the amplitude scaling.

Two narrow spectral lines of equal weight separated by \(\Delta f\) have \(\sigma_f=\Delta f/2\). Their phase-profiled ambiguity function is proportional to \(|\cos(\pi\Delta f\delta t)|\): each maximum can be locally sharp even when peaks separated by \(1/\Delta f\) are globally indistinguishable. A single exact line has zero profiled timing curvature, even at arbitrarily large SNR. Extra shape parameters, low SNR, timing windows and phase priors change these conclusions. An unmodelled burst needs enough shared waveform structure to tie arrival times across sites. A freely varying phase at every frequency in a single detector absorbs a delay exactly.

The 2011 publisher erratum corrects moment placements in the original journal Eqs. (20)–(23). A variance requires the mean of the square and the square of the mean. The normalization above applies to arbitrary waveform scaling. [Fairhurst, v2, Sec. 3](https://arxiv.org/pdf/0908.2356v2) · [Published erratum](https://doi.org/10.1088/1367-2630/13/6/069602)

## Analysis workflows

- [Search on an external trigger and report a distance exclusion](methodology/TRIGGERED-GRB.md)
