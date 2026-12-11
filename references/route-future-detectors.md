# Future detectors

How do geometry, correlated backgrounds and overlapping sources limit separation?

## [What a triangular null channel identifies about detector noise](ET-NULLPSD-001.md)

Determine when null-channel cross spectra recover individual detector PSDs and exhibit a family of indistinguishable noise spectra.

ET-NULLPSD-001 · Einstein Telescope, triangular null stream, PSD identifiability

Prerequisites · [NET-NULL-001](NET-NULL-001.md), [DET-RESP-001](DET-RESP-001.md)

Failure cases · [FAIL-NULLCOV-001](FAIL-NULLCOV-001.md)

Evidence · source_checked, derivation_checked

## [Propagating seismic cross spectra to an Einstein Telescope background estimate](ET-SEISMIC-001.md)

Convert a measured displacement cross spectrum to a strain bias with the transfer functions, phase and baseline normalization of the proposed detector.

ET-SEISMIC-001 · correlated Newtonian noise, ET seismic budget, body waves, displacement cross spectrum

Prerequisites · [SGWB-ORF-001](SGWB-ORF-001.md), [SGWB-SCORE-001](SGWB-SCORE-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Inferring overlapping sources with a joint amplitude fit](LISA-OVERLAP-001.md)

Use noise-weighted waveform overlap to quantify omitted-source bias, joint amplitude uncertainty and the identifiable power of a second source.

LISA-OVERLAP-001 · LISA global fit, source confusion, simultaneous signals, iterative subtraction, waveform overlap

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Null streams and the residual consistency statistic](NET-NULL-001.md)

Construct independent null coordinates and quantify signal leakage from geometry, timing or calibration mismatch.

NET-NULL-001 · left null space, null energy, residual chi-square

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-NULLCOV-001](FAIL-NULLCOV-001.md), [FAIL-FFT-DOF-001](FAIL-FFT-DOF-001.md), [FAIL-NET-RANK-001](FAIL-NET-RANK-001.md), [FAIL-MIRROR-001](FAIL-MIRROR-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Predicting residual Newtonian noise from witness geometry](NOISE-WIENER-001.md)

Compute a witness array's residual target power from the witness and target cross spectra, sensor self-noise and the direction being measured.

NOISE-WIENER-001 · Wiener subtraction, seismic sensor array, Rayleigh waves, multiple coherence

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-CAUSAL-WITNESS-001](FAIL-CAUSAL-WITNESS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Which anisotropic sky powers can a detector network resolve?](SGWB-MAP-001.md)

Estimate angular power from detector cross spectra, propagate its sampling covariance through regularization, and test which sky components are confounded by environmental correlations.

SGWB-MAP-001 · stochastic sky map, dirty map, Fisher matrix, anisotropic cross-correlation, sky resolution operator

Prerequisites · [SGWB-ORF-001](SGWB-ORF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested
