---
id: DETECTOR-SEGMENTS
title: Select observing time, characterize glitches and validate data-quality cuts
sources: [PAPER-DAVIS-DETCHAR, PAPER-LVC-2020]
concepts: [TF-ATOMS-001, BURST-VETO-001, BAYES-JOINTGLITCH-001]
supporting_sources: [DOC-GWOSC-O3-DETAILS, DOC-OMICRON, DOC-GRAVITY-SPY-VOLUNTEER]
---

# Select observing time, characterize glitches and validate data-quality cuts

**Objective.** Define the exposure in which the search could have found a source and assess the instrumental origin of excess power. Start with calibrated strain, instrument state, hardware-injection records, the analysis-specific flag definitions, safe auxiliary channels where available, and the search’s candidate definition. For O2/O3, Davis et al. describe the LIGO procedures. GWOSC documents the public O3 encoding separately. [Davis et al., arXiv:2101.11673v3, §§3.1–3.2, 4–5](https://arxiv.org/abs/2101.11673v3) · [GWOSC O3 technical details, Data Quality and Hardware Injections](https://gwosc.org/O3/o3a_details/)

| Decision | Procedure and evidence to retain | Scope |
|---|---|---|
| Establish the base segments | Record GPS start and stop, instrument, channel, release, observing state and quality flags. “Observing mode” marks a locked instrument accepted for science by its operators. In the GWOSC O3 release a set bit means the data **pass** that flag. DATA corresponds to CAT1. Within each analysis the public pass flags are cumulative. CBC and burst have different definitions. Preserve injection flags separately. | Exposure accounting is fundamental. Bit semantics and products belong to this release. |
| Define valid search time | Intersect detector intervals for the configuration actually searched. Take the union of veto intervals before measuring time lost. Remove gaps and filter warm-up or padding as required by the pipeline. Retain the usable intervals for each detector combination, foreground, background slide and injection denominator. | Community practice. Thresholds, padding and handling of single-instrument time depend on the search. |
| Identify a transient | Inspect strain and auxiliary time–frequency views at multiple durations. An Omicron trigger summarizes a transient found on a multiresolution Q-transform tiling. An omega scan shows the local morphology. Gravity Spy attaches human or learned morphology labels to images. Document the channel, tile/cluster selection, label source, time and classification confidence when available. | Instrument diagnosis. A morphology can have multiple causes. A loud tile or a class probability has no network false-alarm rate of its own. |
| Trace coupling | Compare time, duration and frequency content with relevant instrument or environmental sensors. Check coincidence against chance coincidence at the observed trigger rate. Follow a plausible transfer path with subsystem experts, controlled disturbances or configuration changes. Distinguish a surveyed channel with no coincident response from one with no data. | Widely used. HVeto's ranked rounds over safe auxiliary trigger lists are one implementation. |
| Validate safety | Ask whether displacement in the GW readout can also drive the proposed veto channel. Use instrument coupling knowledge and hardware injections spanning relevant frequencies and amplitudes. Preserve channels of unknown safety for diagnosis. Exclude them from automated veto decisions unless their safety is established for this configuration. | Fundamental for a veto claimed safe. The O3 LIGO study used 20–700 Hz sine-Gaussian hardware injections at specified strengths and repeated each excitation with 5 s spacing (§4.1.3). |
| Choose mitigation | For a reproducible instrumental coupling, form veto segments from the witness and assess their effect on the search. For a very loud short glitch, consider a tapered time-domain gate before filtering. For an overlapping signal and glitch, joint reconstruction can preserve information when a gate would remove signal power. Reassess the candidate using the same search rules used in significance calibration. | Alternatives serve different purposes. O2/O3 CAT2 criteria differed for CBC and burst, and some burst analyses applied CAT3 after trigger generation (§5.2). |

**Evaluate a proposed veto.** On a declared base segment list, deadtime is the duration of the union removed divided by the analyzable duration. Glitch-removal efficiency is the fraction of the declared trigger sample in those intervals. Specify the trigger generator, threshold, clustering, coincidence tolerance and prior veto rounds. For events uniform in analyzable time and independent of the veto, the expected removed fraction equals deadtime. Nonstationary rates invalidate a simple coincidence argument. High efficiency/deadtime can justify investigating a witness. Establish the gain for the astrophysical search through injections and background evaluated after the cut. In Davis et al. Fig. 10 the comparison is paired and stratified by chirp mass at two iFAR thresholds. The reported gain depends on both mass and operating point. [Davis et al., §§5.2–5.4, Table 2, Figs. 8–11](https://arxiv.org/pdf/2101.11673v3)

**Report the event decision.** Show an annotated strain time–frequency view for each participating observatory, relevant auxiliary measurements, usable time, vetoes and data gaps, and what the investigations imply for ranking and inference. Keep instrument attribution, search significance, and parameter bias distinct. Record whether the decision was available at alert time or arose in offline review. Davis et al. give examples of both rapid vetting and subsequent event validation. **Common mistake:** a scattered-light-like arch can motivate a search for seismic or motion coupling, but a label alone cannot establish that the candidate is instrumental. [Davis et al., §§4.2, 5.5, Figs. 4, 12](https://arxiv.org/pdf/2101.11673v3) · [Omicron 4.2.0 documentation](https://virgo.docs.ligo.org/virgoapp/Omicron/) · [Gravity Spy volunteer classifications, record 13904422, Description](https://zenodo.org/records/13904422)

**Mathematical connections.** Omicron’s multiple time–frequency resolutions affect which structure is visible. A coherent search veto operates on a different observable from an auxiliary-channel veto. Joint signal/glitch inference requires specifying both components. [Time–frequency atoms](../TF-ATOMS-001.md) · [Coherent burst veto](../BURST-VETO-001.md) · [Joint signal/glitch models](../BAYES-JOINTGLITCH-001.md)

## Related references

- [TF-ATOMS-001](../TF-ATOMS-001.md)
- [BURST-VETO-001](../BURST-VETO-001.md)
- [BAYES-JOINTGLITCH-001](../BAYES-JOINTGLITCH-001.md)
- [O3 Data Set Technical Details](https://gwosc.org/O3/o3a_details/) · GWOSC O3 technical details snapshot
- [Omicron](https://virgo.docs.ligo.org/virgoapp/Omicron/) · 4.2.0
- [Gravity Spy Volunteer Classifications of LIGO Glitches](https://zenodo.org/records/13904422) · Zenodo record 13904422
