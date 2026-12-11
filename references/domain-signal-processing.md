# signal-processing

## [Folded discrete periodogram and Fourier noise covariance](DSP-PSD-001.md)

Convert a real finite record into a one-sided density per hertz, integrate it consistently, and synthesize coloured Gaussian strain with that target density.

DSP-PSD-001 · periodogram, one-sided PSD, rFFT bin folding, spectral density, noise synthesis, Parseval, Welch averaging

Failure cases · [FAIL-DSP-001](FAIL-DSP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested, real_data_tested

## [Unit-variance whitening on a real discrete Fourier grid](DSP-WHITEN-001.md)

Derive the multiplier that maps a known one-sided folded PSD to identity time-domain covariance and distinguish it from unit-complex-variance spectral whitening.

DSP-WHITEN-001 · whitening, one-sided ASD, unit variance, inverse spectral factor, coloured noise

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-DSP-001](FAIL-DSP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Taper-induced covariance between Fourier bins](DSP-WINDOW-001.md)

Calculate the covariance and pseudo-covariance induced by a real taper and diagnose overcounted time-frequency degrees of freedom.

DSP-WINDOW-001 · spectral leakage, Hann window, frequency-bin correlation, pseudo-covariance, effective degrees of freedom

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-DSP-001](FAIL-DSP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Choosing time-frequency atoms for transient strain](TF-ATOMS-001.md)

Choose the window or wavelet scale from the burst duration and bandwidth, and propagate the atom overlap into the noise covariance.

TF-ATOMS-001 · short-time Fourier transform, STFT, continuous wavelet transform, Q-transform, multiresolution analysis, Heisenberg uncertainty, dyadic wavelets, spectral leakage

Prerequisites · [DSP-WINDOW-001](DSP-WINDOW-001.md), [DSP-WHITEN-001](DSP-WHITEN-001.md)

Failure cases · [FAIL-TFCOH-001](FAIL-TFCOH-001.md)

Evidence · source_checked, derivation_checked

## [Uniform map error and persistent-feature survival](TF-BOTTLENECK-001.md)

Use bottleneck stability to transfer a simultaneous uncertainty band from a scalar image into a topological existence statement.

TF-BOTTLENECK-001 · bottleneck stability, persistence diagram distance, topological confidence band, diagonal matching

Prerequisites · [TF-FILTRATION-001](TF-FILTRATION-001.md)

Evidence · source_checked, derivation_checked

## [Window occupancy, overlap and weak-signal excess-power gain](TF-BOXSCALE-001.md)

Relate a multiscale box statistic to track filling fraction and compute its correlation under overlapping placements.

TF-BOXSCALE-001 · HACR box size, overlapping box averages, occupancy loss

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md)

Evidence · source_checked, derivation_checked

## [Stable inversion of a redundant analysis frame](TF-DUAL-001.md)

Use the lower frame bound to bound waveform error and recover a consistent coefficient vector after editing a spectrogram.

TF-DUAL-001 · canonical dual, frame bounds, coefficient consistency, Moore–Penrose synthesis

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md)

Evidence · source_checked, derivation_checked

## [Which lost time-frequency coefficients destroy an inverse?](TF-ERASURE-001.md)

A missing atom changes the frame operator by a rank-one term. Its leverage determines exact recoverability after one erasure.

TF-ERASURE-001 · frame erasures, leverage score, missing tiles, Naimark projection

Prerequisites · [TF-DUAL-001](TF-DUAL-001.md)

Evidence · source_checked, derivation_checked

## [Connected-component persistence of a time-frequency image](TF-FILTRATION-001.md)

Measure prominence across levels while tracking how adjacency, boundary choices and phase removal constrain what the descriptor can distinguish.

TF-FILTRATION-001 · persistent homology, superlevel filtration, elder rule, component persistence, merge tree

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md)

Evidence · source_checked, derivation_checked

## [The null law of energy in a fixed redundant tile](TF-GRAM-LAW-001.md)

Find the independent Gaussian coordinates behind tile power using the spectrum of the weighted atom Gram matrix.

TF-GRAM-LAW-001 · weighted exponential sum, effective degrees of freedom, redundant pixel energy

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [STAT-GAUSS-001](STAT-GAUSS-001.md)

Evidence · source_checked, derivation_checked

## [Subpixel ridge normals and coordinate geometry](TF-HESSIAN-001.md)

Localize a differentiable time-frequency ridge and expose the metric choice hidden in a Hessian eigenvector.

TF-HESSIAN-001 · Steger ridge, Hessian normal, subpixel localization, Gaussian derivative

Prerequisites · [TF-RIDGE-001](TF-RIDGE-001.md)

Evidence · source_checked, derivation_checked

## [Reassigning time-frequency coefficients and recovering oscillatory ridges](TF-RIDGE-001.md)

Distinguish an energy concentration, a phase-derived frequency estimate and a recoverable mode in a multicomponent transient.

TF-RIDGE-001 · time-frequency reassignment, synchrosqueezing, Wigner–Ville distribution, ridge detection, instantaneous frequency, cross-term interference

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md)

Evidence · source_checked, derivation_checked

## [Selecting a transverse scale for a faint line](TF-RIDGESCALE-001.md)

Derive how smoothing changes ridge curvature, feature width and the resolution of adjacent tracks.

TF-RIDGESCALE-001 · scale-normalized derivative, ridge width, line merger, smoothing bandwidth

Prerequisites · [TF-HESSIAN-001](TF-HESSIAN-001.md)

Evidence · source_checked, derivation_checked
