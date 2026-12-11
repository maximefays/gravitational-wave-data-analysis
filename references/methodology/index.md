# Choose a gravitational-wave analysis workflow

For a design, implementation or review, start with the observing problem. Follow it from data selection through the event or estimator definition to the reported result. The linked concept entries explain the statistics and physics behind each decision.

| Research question | Workflow and controls |
|---|---|
| How do I search for minute-long tracks, set an iFAR of 50 years and measure sensitivity? | [Long-duration burst search](BURST-LONG.md) → [choose the operating point](SIGNIFICANCE-THRESHOLDS.md) → [measure recovery](INJECTIONS-RECOVERY.md). |
| How do short bursts, glitch classes and overlapping pipelines change significance? | [Short bursts and candidate follow-up](BURST-SHORT.md) → [time slides, event counting and finite tails](SIGNIFICANCE-SLIDES.md). |
| Can a background percentile, a loudest event or a model of the tail support this FAR? | [Threshold definitions and examples](SIGNIFICANCE-THRESHOLDS.md) → [background construction, dependence and reporting](SIGNIFICANCE-SLIDES.md). |
| How do I turn software or hardware injections into a strain or rate statement? | [Response, matching and efficiency curves](INJECTIONS-RECOVERY.md) → [population weights, volume, time and rate](INJECTIONS-POPULATION.md). |
| Does a classifier or a segmentation improvement find more astrophysical events? | [Evaluation of learned searches](ML-SEARCH.md) → [event-level background](SIGNIFICANCE-SLIDES.md) → [matched injection comparison](INJECTIONS-RECOVERY.md). |
| Which strain, segments, masks and PSD are appropriate? | [Data selection and vetoes](DETECTOR-SEGMENTS.md) → [conditioning, spectral estimation and signal preservation](DETECTOR-CONDITIONING.md). |
| Is the apparent noise reduction physical, reproducible and safe for signals? | [Witness subtraction](NOISE-SUBTRACTION.md) → [seismic arrays, Newtonian noise and proxy targets](NOISE-NEWTONIAN.md). |
| How do I produce a compact-binary candidate table and infer source properties? | [CBC search and catalog selection](CBC-CATALOG.md) → [event parameter estimation](PE-EVENT.md) → [selection for population inference](INJECTIONS-POPULATION.md). |
| How do I follow up CW outliers and quote a bandwise strain limit? | [All-sky continuous waves](CW-ALLSKY.md). |
| What background does a detector-pair cross spectrum constrain? | [Isotropic stochastic backgrounds](SGWB-ISOTROPIC.md) → [environmental witnesses](NOISE-SUBTRACTION.md). |
| How do I use an external trigger, or interpret a GRB distance exclusion? | [On-source and off-source searches](TRIGGERED-GRB.md) → [loudest-event sensitivity](SIGNIFICANCE-THRESHOLDS.md). |
| How should I plan and report electromagnetic follow-up of a GW alert? | [GW alert revisions, sky coverage and counterpart limits](MULTIMESSENGER-FOLLOWUP.md). |
| What does a third-generation detector study demonstrate with simulated observations? | [Einstein Telescope mock challenge](3G-MOCK-CHALLENGE.md) → [Newtonian-noise assumptions](NOISE-NEWTONIAN.md). |
| How should the paper describe this candidate, sensitivity or upper limit? | [Scientific reporting](REPORTING.md) and [searchable glossary](GLOSSARY.md). |

## Decide what transfers

| Scope | How to use the evidence |
|---|---|
| Fundamental requirement | Carry the conditioning, units, selection, noise exposure or prior that defines the observable. For example, an event count needs a duration to yield an event rate. |
| Recurring community practice | Name the searches that use the procedure. Time shifts and waveform-specific injection curves recur in all-sky transient searches. Other signal models can need different calibrations. |
| Pipeline convention | Identify the event builder, ranking statistic, classes, veto logic and matching rules. Recalibrate when any of these changes. |
| Observing-run choice | Cite the run, detectors, live time, data release and edition for numerical settings or performance. |
| Researcher decision | State the science target and justify choices of operating point, population, loss, fit, comparison set and reporting precision. Record unresolved details explicitly. |
