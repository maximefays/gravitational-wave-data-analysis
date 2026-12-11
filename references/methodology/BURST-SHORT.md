---
id: BURST-SHORT
title: Short-duration all-sky burst search and candidate review
sources: [PAPER-LVK-SHORT-O4A, PAPER-LVK-LONG-O4A]
supporting_sources: [DOC-LVK-SHORT-O4A-SUPPLEMENT]
concepts: [BURST-CONSISTENCY-001, BURST-CLUSTEREXCESS-001, STAT-TRIALS-001]
---

# Short-duration all-sky burst search and candidate review

**Scientific question.** Which transients lasting milliseconds to a few seconds produce a network-coherent cluster above the accidental background? Define detector and frequency coverage, foreground time, expected morphologies and the investigation of existing CBC alerts before interpreting candidate counts. The O4a short search used three pipelines for four analyses, including a high-frequency analysis. [O4a short, Secs. II–III, Fig. 2](https://arxiv.org/pdf/2507.12374v2)

1. Select observing segments and record detector calibration, transient-noise exclusions and remaining livetime. Produce multiresolution maps, select energetic pixels, join nearby pixels, reconstruct the coherent waveform and source direction by maximizing a network likelihood. Preserve coherent and residual/incoherent energy as diagnostic quantities. In O4a, cWB-2G used WDM maps and aggregated pixels within 0.2 s and 640 Hz. XP instead used WaveScan, 0.23 s and 64 Hz aggregation, a coherent-SNR cut above seven and cross-power information. Each setting belongs to its particular event generator. [O4a short, Sec. III.A.1–2](https://arxiv.org/pdf/2507.12374v2) · [Coherent consistency](../BURST-CONSISTENCY-001.md)
2. Rank complete events. Separate event classification from statistical calibration. In 2G+XGB the final score used a monotonic stretch of the classifier output. XP+XGB used a classifier-derived factor multiplying the coherent-energy statistic. 2G+GMM used a Gaussian-mixture score. Save the training, model-selection and background fractions by chunk and reserve noise events for significance estimation. The GMM branch used 5% of background for model selection, 25% for training and 70% for calibration. Document which underlying noise intervals were reused across slides. [O4a short, Sec. III.B, Eq. (1)](https://arxiv.org/pdf/2507.12374v2)
3. Measure the foreground against identically processed nonphysical shifts. Include sky, resolution and frequency selection in both. The 2G high-frequency branch excluded central frequencies below 1600 Hz. The authors applied a factor of two for the region also covered by the low-frequency analysis. Fig. 2 and Sec. III.A.1 give internally different upper endpoints for the low band (2048 and 2028 Hz respectively). The stated 448 Hz overlap is consistent with the figure. Use the configuration for reproduction. [O4a short, Sec. III.A.1 and Fig. 2](https://arxiv.org/pdf/2507.12374v2) · [Trials](../STAT-TRIALS-001.md)
4. Compare the cumulative foreground with the background expectation and its counting bands for each analysis. Examine candidate time, frequency, duration, coherence, residuals, glitch morphology and auxiliary evidence. In Fig. 3 the distribution was shown both inclusive of and after removal of previously alerted CBC candidates using the paper's selection rule. This identifies the residual population being tested. The XP+XGB curve cuts off near the finite exposure of roughly 500 years per chunk. An edge at the calibration limit cannot resolve an ordering of true noise rates beyond that limit. [O4a short, Sec. IV and Fig. 3](https://arxiv.org/pdf/2507.12374v2) · [Slide background](SIGNIFICANCE-SLIDES.md)
5. Inject sky-projected, delayed Gaussian pulses, sine-Gaussians and white-noise bursts in detector data over an amplitude range that spans the efficiency turn-on. Fit recovery versus injected amplitude for each waveform, report \(h_{\rm rss}^{50\%}\), and mark unreached levels. O4a short Table I used iFAR ≥100 years. The long search used iFAR >50 years and different recovery criteria. For a comparison of event generators, calibrate them on the same target rate and population. O4a short notes that calibration uncertainty was omitted from its sensitivity estimates. [O4a short, Sec. V and Table I](https://arxiv.org/pdf/2507.12374v2) · [O4a long, Sec. V](https://arxiv.org/pdf/2507.12282v2)

**Reporting handoff.** Provide the search flow diagram, per-analysis noise and candidate distributions, data-quality follow-up, and sensitivity by morphological class and frequency. The collaboration's v8 supplement lists the sorted Fig. 3 series both with and without CBCs by analysis. These series are suitable provenance for the displayed counts. Reconstructing event selection requires upstream segments, configurations and scoring rules. [Release files, LIGO-P2400601-v8](https://dcc.ligo.org/LIGO-P2400601-v8/public) · [Cluster selection and null distribution](../BURST-CLUSTEREXCESS-001.md)

## Related references

- [BURST-CONSISTENCY-001](../BURST-CONSISTENCY-001.md)
- [BURST-CLUSTEREXCESS-001](../BURST-CLUSTEREXCESS-001.md)
- [STAT-TRIALS-001](../STAT-TRIALS-001.md)
- [Public document attachments to the O4a short burst search](https://dcc.ligo.org/LIGO-P2400601-v8/public) · LIGO-P2400601-v8 attachment index
