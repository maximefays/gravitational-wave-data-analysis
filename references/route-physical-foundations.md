# Physical foundations and modelled signals

How does source dynamics map to strain, energy, detector response and template mismatch?

## [Frequency-band residual test for a matched-filter trigger](CBC-BANDCHI-001.md)

Derive Allen's consistency statistic and its real or complex degrees of freedom for a predetermined waveform and independent Gaussian frequency bands.

CBC-BANDCHI-001 · Allen chi-squared, frequency-bin veto, signal consistency

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked

## [Inspiral energy balance and the observable chirp mass](CBC-CHIRP-001.md)

Infer the leading mass combination and time-frequency residence from a circular radiation-driven inspiral.

CBC-CHIRP-001 · chirp mass, frequency evolution, quadrupole balance

Prerequisites · [PHY-QUAD-001](PHY-QUAD-001.md)

Failure cases · [FAIL-CHIRPMASS-001](FAIL-CHIRPMASS-001.md)

Evidence · source_checked, derivation_checked

## [Template covering, sensitivity loss and population weighting](CBC-COVER-001.md)

Translate an amplitude-match requirement into local template density and then into a population-dependent loss of detectable volume.

CBC-COVER-001 · template placement, covering radius, bank density

Prerequisites · [CBC-METRIC-001](CBC-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Foreground–background point-process rates from ranked candidates](CBC-MARKRATE-001.md)

Convert a distribution of selected candidate scores into signal and background count inference while retaining the distinction between event odds and a noise tail.

CBC-MARKRATE-001 · astrophysical probability, marked Poisson mixture, foreground count

Prerequisites · [CBC-SUBSETRANK-001](CBC-SUBSETRANK-001.md), [BAYES-SELECT-001](BAYES-SELECT-001.md)

Evidence · source_checked, derivation_checked

## [Template mismatch as a projected metric](CBC-METRIC-001.md)

Construct the local template-bank distance after removing extrinsic time and phase and distinguish mismatch from parameter covariance.

CBC-METRIC-001 · template-bank metric, ambiguity function, minimal match

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md), [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [Standard sirens, detector-frame mass and inclination degeneracy](CBC-SIREN-001.md)

Recover the distance scale of a compact binary and identify where waveform data leave source redshift and orientation confounded.

CBC-SIREN-001 · standard siren, redshifted mass, distance-inclination degeneracy

Prerequisites · [CBC-CHIRP-001](CBC-CHIRP-001.md), [DET-RESP-001](DET-RESP-001.md)

Failure cases · [FAIL-CHIRPMASS-001](FAIL-CHIRPMASS-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood ranking with detector participation and censored SNRs](CBC-SUBSETRANK-001.md)

Use the identities of operating and triggered instruments as part of a candidate's mark while integrating over shared source geometry.

CBC-SUBSETRANK-001 · GstLAL likelihood ratio, detector subset, censored network triggers

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md), [CBC-BANDCHI-001](CBC-BANDCHI-001.md)

Evidence · source_checked, derivation_checked

## [Noncentral consistency statistics for mismatched signals](CBC-VETOPOWER-001.md)

Bound the expected frequency-residual power when a real signal misses a matched-filter template, including loud-signal veto failures.

CBC-VETOPOWER-001 · mismatch noncentrality, signal consistency bias, glitch rejection

Prerequisites · [CBC-BANDCHI-001](CBC-BANDCHI-001.md), [CBC-METRIC-001](CBC-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Profiling real linear amplitudes at a fixed phase model](CW-FSTAT-001.md)

Compute a rank-aware F-statistic by projecting the real strain coordinates onto the linear amplitude space of fixed waveforms.

CW-FSTAT-001 · F-statistic, amplitude maximization, continuous-wave detection, matched subspace, generalized likelihood ratio

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Finite light-travel-time antenna response](DET-ARM-001.md)

Construct the direction-dependent complex response when a wave changes during the photon's round trip.

DET-ARM-001 · finite-arm transfer function, long-wavelength approximation, Michelson response

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked

## [Arm-cavity storage, poles and free spectral range](DET-CAVITY-001.md)

Separate optical storage and direction-dependent antenna factors when reasoning about high-frequency response.

DET-CAVITY-001 · Fabry–Perot arm cavity, storage time, cavity pole, free spectral range

Prerequisites · [DET-ARM-001](DET-ARM-001.md)

Evidence · source_checked, derivation_checked

## [Timing bias from frequency-dependent calibration phase](DET-PHASEBIAS-001.md)

Project a small phase error onto the arrival-time and constant-phase directions with the waveform-specific spectral weights.

DET-PHASEBIAS-001 · calibration systematics, phase slope, clock error

Prerequisites · [NET-TIMING-001](NET-TIMING-001.md), [DET-READOUT-001](DET-READOUT-001.md)

Evidence · source_checked, derivation_checked

## [Reconstructing strain from a controlled interferometer](DET-READOUT-001.md)

Restore the displacement removed by differential-arm feedback and propagate amplitude and timing errors into calibrated strain.

DET-READOUT-001 · DARM, external differential arm length, DC readout, response calibration, photon calibrator

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Delay and tensor response of a short burst](DET-RESP-001.md)

Map geocentric polarization coefficients into site strain with a consistent delay sign and covariance frame.

DET-RESP-001 · antenna factor, arrival-time phase, plane wave

Evidence · source_checked, derivation_checked

## [Characteristic strain and SNR per logarithmic frequency](PHY-CHARSTRAIN-001.md)

Compare deterministic waveforms with strain sensitivity curves while retaining Fourier, observation-time and PSD conventions.

PHY-CHARSTRAIN-001 · characteristic strain, noise amplitude per logarithmic frequency, ASD

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Evidence · source_checked, derivation_checked

## [Adiabatic chirps and the number of cycles per logarithmic interval](PHY-CHIRPCYCLES-001.md)

Estimate which part of a chirp contributes coherent SNR from its frequency evolution and amplitude convention.

PHY-CHIRPCYCLES-001 · stationary phase, number of cycles, chirp residence time

Prerequisites · [PHY-CHARSTRAIN-001](PHY-CHARSTRAIN-001.md)

Evidence · source_checked, derivation_checked

## [From strain to directional fluence and radiated burst energy](PHY-FLUX-001.md)

Distinguish a measured line-of-sight fluence from total source energy and integrate broadband signals with their correct frequency moment.

PHY-FLUX-001 · energy flux, isotropic-equivalent energy, burst energetics

Prerequisites · [PHY-HRSS-001](PHY-HRSS-001.md)

Evidence · source_checked, derivation_checked

## [Root-sum-square strain and polarization projection](PHY-HRSS-001.md)

Convert between polarization norms, a detector's measured amplitude and the reported injection strength.

PHY-HRSS-001 · hrss, burst amplitude, polarization Gram matrix

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked

## [Quadrupole radiation and the limits of source reconstruction](PHY-QUAD-001.md)

Relate a retarded mass moment to radiative tensor strain and determine which source motions are invisible at leading order.

PHY-QUAD-001 · quadrupole formula, mass multipoles, transverse projection

Prerequisites · [PHY-TT-001](PHY-TT-001.md)

Evidence · source_checked, derivation_checked

## [Transverse-traceless curvature and what strain measures](PHY-TT-001.md)

Project a symmetric radiative tensor onto its two observable tensor polarizations and relate metric strain to geodesic deviation.

PHY-TT-001 · TT gauge, linearized gravity, geodesic deviation

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked

## [Which anisotropic sky powers can a detector network resolve?](SGWB-MAP-001.md)

Estimate angular power from detector cross spectra, propagate its sampling covariance through regularization, and test which sky components are confounded by environmental correlations.

SGWB-MAP-001 · stochastic sky map, dirty map, Fisher matrix, anisotropic cross-correlation, sky resolution operator

Prerequisites · [SGWB-ORF-001](SGWB-ORF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Gaussian waveform marginalization as an additive signal covariance](SGWB-MARG-001.md)

Integrating latent Gaussian strain shifts the network covariance by the response-projected signal covariance and retains a determinant penalty.

SGWB-MARG-001 · random effects, stochastic templates, covariance likelihood, Gaussian convolution, Woodbury identity

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-NULLCOV-001](FAIL-NULLCOV-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Overlap reduction as a response-weighted angular covariance](SGWB-ORF-001.md)

Construct a Hermitian signal cross spectrum by propagating independent sky-polarization modes through detector responses with the correct phase and sky normalization.

SGWB-ORF-001 · overlap reduction function, isotropic stochastic background, anisotropic covariance kernel, directional overlap

Prerequisites · [SGWB-MARG-001](SGWB-MARG-001.md), [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Cross power with uncertain independent detector variances](SGWB-SCORE-001.md)

Separate covariance-likelihood terms, derive the local cross-power score after accounting for unknown auto-noise, and identify an exact instrumental common-mode degeneracy.

SGWB-SCORE-001 · stochastic cross-correlation, efficient score, covariance confounding, common-mode instrumental noise

Prerequisites · [SGWB-MARG-001](SGWB-MARG-001.md)

Evidence · source_checked, derivation_checked, numerical_tested
