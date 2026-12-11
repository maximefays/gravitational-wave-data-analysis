---
id: LISA-OVERLAP-001
title: Inferring overlapping sources with a joint amplitude fit
domain: future-detectors
status: verified
summary: Use noise-weighted waveform overlap to quantify omitted-source bias, joint amplitude uncertainty and the identifiable power of a second source.
aliases: [LISA global fit, source confusion, simultaneous signals, iterative subtraction, waveform overlap]
prerequisites: [STAT-MATCH-001]
related_concepts: [PE-FISHER-001, STAT-TRIALS-001]
sources: [PAPER-SPERI-2022]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Inferring overlapping sources with a joint amplitude fit

Speri et al. describe a LISA analysis in which fits for the different source classes and the instrument noise are revisited as data accumulate. The following reduction quantifies the cost of fitting one source in isolation. Fix two detector-response waveforms and a positive-definite noise covariance. Whiten both waveforms and data in the same metric and normalize each waveform to unit norm. In real coordinates write \(y=a u+b v+\epsilon\), with independent unit-variance Gaussian noise components and signed amplitudes \(a,b\) in units of isolated-template SNR. The overlap \(c=u^\top v\) is dimensionless. Coincidence in time or frequency by itself does not determine \(c\). [Speri et al., pp. 1359–1360 and Fig. 2](https://doi.org/10.1038/s41550-022-01849-y)

**Omitted sources and repeated subtraction.** Fitting \(u\) alone gives \(u^\top y\), whose expectation is \(a+c b\). Subtracting that fit removes the projection of the second waveform along \(u\). To recover the joint solution, update \(a=u^\top y-c b\), then \(b=v^\top y-c a\), and revisit the first fit. Each full sweep multiplies the second coefficient's error relative to the joint solution by \(c^2\). Orthogonal templates converge in one sweep. At \(c=0.99\), eight complete sweeps still leave 85.15% of the initial second-coefficient error. This convergence rate concerns exact conditional maximization for a linear fixed-covariance model. A full LISA analysis also searches for shapes and source counts.

**Uncertainty and identifiability.** For \(|c|<1\), the joint covariance has diagonal \(1/(1-c^2)\) and off-diagonal \(-c/(1-c^2)\). Solve the whitened system by QR or SVD and record rank. At \(|c|=1\) only \(a+c b\) is identifiable. A minimum-norm solver then returns one representative pair. Longer observations or antenna modulation can help if they lower the noise-weighted overlap. A changed response requires recomputing the overlap.

**A fixed second-source test.** Let \(q=(v-c u)/\sqrt{1-c^2}\). The decrease in residual squared norm on adding the second amplitude is \((q^\top y)^2\). It has a central \(\chi^2_1\) law for \(b=0\), regardless of the first amplitude. Its noncentrality for a fixed \(b\) is \(b^2(1-c^2)\). Recalibrate if the second shape was selected by searching the residual, if the amplitude is constrained in sign or the covariance is fitted from the same observation. VAL-OVERLAP-001 measured 66.69%, 21.65% and 1.69% recovery of \(b=3\) at overlaps 0, 0.8 and 0.99 and a common 1% single-trial false-alarm probability. Each value uses 60,000 synthetic trials. These results condition on known whitening and a real one-amplitude waveform per source.
