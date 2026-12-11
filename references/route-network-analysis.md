# Coherent network analysis

Which polarizations or source directions does this detector configuration identify?

[Coherent and adaptive likelihoods](syntheses-coherent-and-adaptive-subspace-likelihoods.md)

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

## [Which waveform components does a regularized network fit measure?](INV-REG-001.md)

Resolve regularized estimates into data-constrained and prior-constrained modes, and propagate each kind of uncertainty.

INV-REG-001 · linear inverse problem, nonlinear inverse problem, Tikhonov, Gaussian prior, variational regularization, resolution matrix, identifiability

Prerequisites · [NET-RECON-001](NET-RECON-001.md)

Failure cases · [FAIL-CLEAN-GUIDE-001](FAIL-CLEAN-GUIDE-001.md)

Evidence · source_checked, derivation_checked

## [Waveform constraints in a nearly aligned burst network](NET-CONSTRAINT-001.md)

Choose and calibrate a fixed-direction gain or an SNR-variability fit when both polarizations are mathematically observable but one is weak.

NET-CONSTRAINT-001 · dominant polarization frame, alignment factor, constraint likelihood, SNR variability, cWB regulator

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md), [NET-RANK-001](NET-RANK-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Circular-polarization localization and the face-on likelihood singularity](NET-HELICITY-001.md)

Separate rank-one circular matched subspaces from a population-marginalized two-polarization binary likelihood.

NET-HELICITY-001 · helicity, circular polarization, face-on binary, prior-volume effects

Prerequisites · [CBC-SIREN-001](CBC-SIREN-001.md), [NET-MIRRORMATCH-001](NET-MIRRORMATCH-001.md)

Evidence · source_checked, derivation_checked

## [Amplitude consistency at timing-degenerate sky positions](NET-MIRRORMATCH-001.md)

Quantify how much coherent SNR a mirror solution can retain when its relative delays match exactly.

NET-MIRRORMATCH-001 · mirror sky position, network amplitude consistency, response plane overlap

Prerequisites · [NET-TRIANG-001](NET-TRIANG-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked

## [Null streams and the residual consistency statistic](NET-NULL-001.md)

Construct independent null coordinates and quantify signal leakage from geometry, timing or calibration mismatch.

NET-NULL-001 · left null space, null energy, residual chi-square

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-NULLCOV-001](FAIL-NULLCOV-001.md), [FAIL-FFT-DOF-001](FAIL-FFT-DOF-001.md), [FAIL-NET-RANK-001](FAIL-NET-RANK-001.md), [FAIL-MIRROR-001](FAIL-MIRROR-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Shared-support polarization wavelets and the ellipticity restriction](NET-POLATOMS-001.md)

Linking atom supports preserves a common morphology while allowing frequency-dependent polarization ratios; observational discrimination depends on the network metric.

NET-POLATOMS-001 · relaxed polarization, BayesWave elliptical polarization, shared wavelet support

Prerequisites · [NET-CONSTRAINT-001](NET-CONSTRAINT-001.md), [NET-RANK-001](NET-RANK-001.md)

Failure cases · [FAIL-POLAVERAGE-001](FAIL-POLAVERAGE-001.md)

Evidence · source_checked, derivation_checked

## [Coherent profile likelihood as a signal-space projection](NET-PROJ-001.md)

Profile arbitrary complex polarization coefficients in a known Gaussian covariance and compute the fixed-design GLRT.

NET-PROJ-001 · GLRT, matched subspace detector, coherent energy, excess power

Prerequisites · [DET-RESP-001](DET-RESP-001.md), [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-CSD-001](FAIL-CSD-001.md), [FAIL-COV-001](FAIL-COV-001.md), [FAIL-TRIALS-001](FAIL-TRIALS-001.md), [FAIL-NET-RANK-001](FAIL-NET-RANK-001.md), [FAIL-ADAPT-001](FAIL-ADAPT-001.md), [FAIL-SUBSPACE-001](FAIL-SUBSPACE-001.md), [FAIL-INDEPENDENT-LATENTS-001](FAIL-INDEPENDENT-LATENTS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested, real_data_tested

## [Two-detector identifiability with free polarizations](NET-RANK-001.md)

Distinguish a measurement-space consistency test from conditional inversion of two polarization amplitudes.

NET-RANK-001 · two-detector paradox, saturated signal model, coaligned network

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-RECON-001](FAIL-RECON-001.md), [FAIL-NET-RANK-001](FAIL-NET-RANK-001.md), [FAIL-INV-001](FAIL-INV-001.md), [FAIL-MIRROR-001](FAIL-MIRROR-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Polarization reconstruction and singular-value regularization](NET-RECON-001.md)

Quantify polarization noise amplification, regularization bias and the difference between a fitted response and a projector.

NET-RECON-001 · Moore-Penrose inverse, polarization degeneracy, Tikhonov, truncated SVD, three-detector burst inversion, timing mirror

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-RECON-001](FAIL-RECON-001.md), [FAIL-GRAM-ENDPOINT-001](FAIL-GRAM-ENDPOINT-001.md), [FAIL-EXTREME-001](FAIL-EXTREME-001.md), [FAIL-MIRROR-001](FAIL-MIRROR-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Polarization coherency and the order of Stokes averaging](NET-STOKESGRAM-001.md)

Rank of the two-polarization coherency matrix distinguishes per-frequency deterministic polarization from spectral or posterior mixtures.

NET-STOKESGRAM-001 · Stokes parameters, polarization coherency, fractional circular polarization

Prerequisites · [NET-POLATOMS-001](NET-POLATOMS-001.md)

Failure cases · [FAIL-POLAVERAGE-001](FAIL-POLAVERAGE-001.md)

Evidence · source_checked, derivation_checked

## [Measuring multichannel coherence in a time-frequency neighborhood](NET-TFCOH-001.md)

Derive the finite-sample null for sample spectral coherence and distinguish a shared component from a sky-consistent transient.

NET-TFCOH-001 · multichannel time-frequency coherence, magnitude-squared coherence, coherence matrix, cross-spectral matrix, correlated instrumental line

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-TFCOH-001](FAIL-TFCOH-001.md)

Evidence · source_checked, derivation_checked

## [Arrival-time information after profiling unknown phase](NET-TIMING-001.md)

Compute timing precision from normalized noise-weighted bandwidth and identify when a timing estimate ceases to be local.

NET-TIMING-001 · timing accuracy, effective bandwidth, phase-time degeneracy

Prerequisites · [PE-FISHER-001](PE-FISHER-001.md), [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked

## [Network triangulation with a common unknown arrival time](NET-TRIANG-001.md)

Eliminate the common arrival epoch before turning timing precision into a local sky-area estimate.

NET-TRIANG-001 · arrival-time triangulation, tangent-plane localization, baseline geometry

Prerequisites · [NET-TIMING-001](NET-TIMING-001.md), [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked

## [Angles between response subspaces and worst-case signal loss](RMT-ANGLES-001.md)

Singular values of a cross-basis Gram matrix determine best and worst retained coherent power across all polarizations.

RMT-ANGLES-001 · principal angles, canonical correlations, chordal distance, worst-case polarization mismatch

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-CCA-SATURATION-001](FAIL-CCA-SATURATION-001.md)

Evidence · source_checked, derivation_checked

## [The zero singular directions in a response-perturbation bound](RMT-GRAM-GAP-001.md)

Use the full Gram spectrum when propagating calibration error into weak right or left singular subspaces.

RMT-GRAM-GAP-001 · singular-vector perturbation, Wedin, Gram spectrum, rank-deficient boundary

Prerequisites · [RMT-GAP-001](RMT-GAP-001.md)

Failure cases · [FAIL-GRAM-ENDPOINT-001](FAIL-GRAM-ENDPOINT-001.md)

Evidence · source_checked, derivation_checked

## [Detecting a signal subspace in deterministic interference](STAT-SUBSPACE-001.md)

Profile the same nuisance mean under both hypotheses, count the remaining signal directions, and calibrate the statistic for a known noise level or a fitted scalar variance.

STAT-SUBSPACE-001 · matched subspace detector, interference rejection, nested linear models, partial F-test

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-SUBSPACE-001](FAIL-SUBSPACE-001.md)

Evidence · source_checked, derivation_checked, numerical_tested
