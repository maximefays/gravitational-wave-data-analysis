---
id: TRIGGERED-GRB
title: Search on an external trigger and report a distance exclusion
sources: [PAPER-LVC-GRB-O2]
concepts: [BURST-DESIGN-001, NET-TIMING-001, STAT-TRIALS-001]
---
# Search on an external trigger and report a distance exclusion

**Inputs.** Record the alert catalogue and selection, trigger time, localization and its uncertainty, burst duration, expected physical lag and available detector network. Freeze the sky tile set, on-source interval and treatment of multiple triggers before inspecting on-source rankings. Windows and progenitor priors depend on the messenger and emission model. [O2 GRB analysis, published-format arXiv v3, §§2–3](https://arxiv.org/pdf/1907.01443v3)

| Decision | Modeled O2 GRB search | Generic transient O2 search |
|---|---|---|
| Target | Short and ambiguous GRBs with potentially EM-bright BNS/NSBH progenitors | Short, ambiguous and long GRBs |
| Window | PyGRB used [−5,+1) s about the trigger | X-Pipeline started at −600 s and ended at the later of +60 s or the reported T90 endpoint |
| Measurement | Reweighted coherent matched-filter SNR, with the restricted template population | Coherent excess power consistent with the sky uncertainty, with background rejection configured on off-source data |
| Calibration | Loudest on-source rank against loudest ranks in 6 s off-source trials, with additional trials from time shifts | Off-source maxima from 660 s trials as described in §3.2. Identify extended on-source windows in per-GRB reporting |

**Procedure.** Project the GW response onto the external sky hypothesis, propagating timing and positional uncertainty. Apply consistent conditioning and rank selection to on- and off-source hypotheses, and state actual live coverage when data are interrupted. Adjacent off-source trials should represent the same detector state. Extended time slides can increase exposure while reusing single-detector data. Report how many trials admitted a louder event and how no-trigger trials enter the comparison. O2 Fig. 1 displays bounds for trials without an on-source trigger. [O2 §§3–4, Fig. 1 and Table 3](https://arxiv.org/pdf/1907.01443v3) · [Timing geometry](../NET-TIMING-001.md)

**Sensitivity and interpretation.** In off-source data, inject the conditioning population (e.g. beamed binary orientations or a selected burst waveform). Find the distance at which 90% are recovered louder than the observed on-source maximum. Quote this D90 per trigger, model, prior and calibration treatment. A median over searched GRBs is a summary of many different thresholds and antenna responses. Table 1 and Figs. 2 and 4 present model-specific distributions. This construction supports a conditional exclusion for a source at the trigger; it does not measure its distance. [O2 §§3–5](https://arxiv.org/pdf/1907.01443v3) · [Burst search design](../BURST-DESIGN-001.md)

**Population question.** A per-GRB p-value tests its own on-source window. An ensemble test can seek a small excess of low p-values. State which GRBs enter, how a known association is handled, how sensitivity weights are chosen and how the combined statistic is calibrated. The O2 modeled search applied a weighted binomial test to the lowest 5% after excluding GRB 170817A. Report the single-trigger and ensemble results independently. [O2 §4 and Fig. 1](https://arxiv.org/pdf/1907.01443v3) · [Search trials](../STAT-TRIALS-001.md)

## Related references

- [BURST-DESIGN-001](../BURST-DESIGN-001.md)
- [NET-TIMING-001](../NET-TIMING-001.md)
- [STAT-TRIALS-001](../STAT-TRIALS-001.md)
