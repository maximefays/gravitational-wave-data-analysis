---
id: CW-ALLSKY
title: Search for persistent emission from an isolated spinning neutron star
sources: [PAPER-LVK-CW-O3]
supporting_sources: [SUPP-CW-O3]
concepts: [CW-FSTAT-001, TF-HOUGH-001]
---
# Search for persistent emission from an isolated spinning neutron star

**Design.** Specify the reference epoch, sky region, frequency, frequency derivatives, signal phase model, amplitude convention and usable data from each detector. A targeted pulsar search can use a measured ephemeris. A directed search fixes a sky position but may search over spin evolution. An all-sky search must budget templates and follow-up over sky as well. The O3 isolated-star search used four pipelines with different coverage. Isolated-star upper limits exclude binary orbital modulation from their advertised population. [O3 isolated search v1, §§I–III, Fig. 1 and Table I](https://arxiv.org/pdf/2201.00697v1)

1. Form short Fourier transforms or coherent statistics over a stated interval. Choose coherence time and grid spacing together so the modeled Doppler and intrinsic drift stay resolved within the mismatch budget. O3 FrequencyHough used 8192 s FFTs at 10–128 Hz and 1024 s at 1024–2048 Hz. Table II gives the intermediate bands. Transform resolution is the inverse FFT duration. The subsequent search grid can be finer. [O3 v1, §IV A, Table II](https://arxiv.org/pdf/2201.00697v1)
2. Correct for detector motion at each sky position. O3 FrequencyHough and SkyHough stacked power-derived peaks along the predicted frequency evolution. SOAP accumulated track evidence using the Viterbi algorithm. The time-domain F-statistic pipeline coherently corrected six-day segments, then required parameter-space coincidences between segments. [O3 v1, §III C](https://arxiv.org/pdf/2201.00697v1) Retain the noise weights, detector combinations, selection in each subband and exclusions near instrumental lines. SkyHough, FrequencyHough, time-domain F-statistic and SOAP have different statistics. Report parameter-space coverage alongside any sensitivity comparison. [Hough selection](../TF-HOUGH-001.md) · [Coherent amplitude maximization](../CW-FSTAT-001.md)
3. Test outliers for multi-detector consistency, proximity to lines or hardware injections, and evolution as coherence grows. O3 SkyHough used a staged follow-up with consistency brackets calibrated on injections. Tables IV–V specify its stages and brackets. Table X counts surviving candidates. Figs. 6–8 illustrate line-related outliers. Record the disposition and sensitivity cost at each stage. A terrestrial spectral artifact can accumulate power across many segments.
4. For a null result report the intrinsic amplitude limit or sensitivity per subband, orientation/population convention, detection confidence, injection or analytic construction, masked bands and calibration scope. The three injection-based pipelines and the analytic FrequencyHough construction are distinguished in §III E. SkyHough Figs. 9–12 show the noise estimate, recovery against sensitivity depth, interpolation and resulting amplitude sensitivity. The conventional depth is square-root PSD divided by intrinsic amplitude, in inverse square-root hertz. Identify the PSD averaging prescription.

**Reporting decision.** Comparing the lowest point on two curves requires common frequency coverage, spin range, population, confidence construction and an account of vetoed bins. A single nominal coherent-statistic null does not calibrate the loudest all-sky candidate over the complete grid. Publish a machine-readable table keyed by pipeline, frequency bin and validity flag. The collaboration’s supplement separates pipeline products. [O3 CW supplement, P2100367-v13](https://dcc.ligo.org/LIGO-P2100367-v13/public)

## Related references

- [CW-FSTAT-001](../CW-FSTAT-001.md)
- [TF-HOUGH-001](../TF-HOUGH-001.md)
- [O3 all-sky isolated search supplementary files](https://dcc.ligo.org/LIGO-P2100367-v13/public) · DCC LIGO-P2100367-v13
