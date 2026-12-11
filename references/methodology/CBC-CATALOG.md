---
id: CBC-CATALOG
title: Build a compact-binary search and interpret its candidate list
sources: [PAPER-GWTC2-O3A]
supporting_sources: [DOC-PYCBC-OFFLINE, DOC-GWOSC-GWTC2]
concepts: [CBC-COVER-001, CBC-BANDCHI-001, CBC-MARKRATE-001]
---
# Build a compact-binary search and interpret its candidate list

**Question.** Which clustered candidates pass a declared catalog selection, over what live observing time, and for which binaries is that search sensitive? GWTC-2 documents one offline O3a design. Record the strain and calibration release, site availability, vetoes, band, PSD estimator, detector-frame template bank and recovered injection set before interpreting its event table. [GWTC-2 v3, §§III–IV and VI](https://arxiv.org/pdf/2010.14527v3)

1. Define the bank and the sources it represents. Specify mass and spin coordinates, frame, waveform approximant, lower frequency, duration cuts and minimal match. Table II partitions the GstLAL bank into regions with different starting frequencies and minimal matches. Bank coverage applies to the approximant and PSD used for placement. Measure sensitivity to waveforms outside that family separately. [Bank coverage](../CBC-COVER-001.md)
2. Match-filter conditioned data against the bank. Reduce the template/time field to triggers, then test whether the signal power is distributed as expected for the best-matching template. Record the effects of mismatch, glitches and clustering. O3a PyCBC used Hanford–Livingston coincidence. GstLAL also ranked single-instrument events using a penalty and detector-characterization information. Record the active detector subset for each candidate. [Band-consistency test](../CBC-BANDCHI-001.md)
3. Rank and calibrate the retained event population. O3a PyCBC used multiples of 0.1 s to shift Livingston triggers against Hanford. GstLAL used a likelihood-ratio statistic with SNR, consistency, network timing/phase, detector sensitivity and a template population model. A separate PyCBC BBH-focused configuration restricted the mass region before O3 analysis. Quote the pipeline, search class, effective background exposure or noise model, and search-level trials treatment with every FAR. [GWTC-2 v3, §IV A–D](https://arxiv.org/pdf/2010.14527v3)
4. Report the inclusion rule and class-specific interpretation. Table IV lists 39 candidates satisfying a FAR threshold of 2 per year in at least one analysis. The BBH astrophysical probabilities in §IV D require signal and terrestrial rate densities. The most significant result across pipelines and a probability calibrated for their union answer different questions. [Foreground and background rates](../CBC-MARKRATE-001.md)
5. At the same declared selection, tabulate recovered injections against the target population, with calibration and counting uncertainty. For a union count each injection once if any participating search recovered it. GWTC-2 §IV C, Eq. (3) defines a rate-weighted surveyed hypervolume for its redshift evolution. State the population and reference rate when comparing numbers across catalogs.

**Reproducible outputs.** Preserve segment lists, bank/configuration identifiers, noise-estimation epochs, vetoes, coincidence and clustering rules, candidate time/IFO/SNR/rank/FAR and upper-bound conventions, injection metadata and an observing-time or population-weighted exposure. The PyCBC offline workflow documentation separates the slide interval, final clustering window and injection-matching window in the configuration. Its example settings belong to that example. The choice of bank, targeted subsearches and inclusion threshold belongs to the study. [PyCBC workflow, Configuration file](https://pycbc.org/pycbc/latest/html/workflow/pycbc_make_offline_search_workflow.html)

**Version control in a scientific report.** Identify the catalog and event-release version alongside reported values. GWOSC distinguishes its event-list display from individual pipeline results and documents subsequent GWTC-2.1 reanalysis. A retracted online alert, a marginal offline candidate and an event selected for parameter estimation have different selection histories. [GWTC-2 release documentation](https://gwosc.org/GWTC-2/)

## Related references

- [CBC-COVER-001](../CBC-COVER-001.md)
- [CBC-BANDCHI-001](../CBC-BANDCHI-001.md)
- [CBC-MARKRATE-001](../CBC-MARKRATE-001.md)
- [Offline search workflow](https://pycbc.org/pycbc/latest/html/workflow/pycbc_make_offline_search_workflow.html) · Page snapshot on retrieval date
- [GWTC-2 Data Release Documentation](https://gwosc.org/GWTC-2/) · Page snapshot on retrieval date
