# Time-frequency analysis

Which atoms resolve the feature and which noise coefficients remain dependent?

[Image, path and phase comparisons](syntheses-weak-tracks-in-time-frequency-images.md)

## [Detecting weak tracks with a graph of admissible burst morphologies](BURST-GRAPH-001.md)

Use a longest-path recursion to cluster pixels with a morphology prior and calibrate the later coherent network ranking separately.

BURST-GRAPH-001 · dynamic programming, coherent WaveBurst, Wavegraph, graph-based clustering, path-integrated statistic, extended structure, weak track detection

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-SHARED-PREFIX-001](FAIL-SHARED-PREFIX-001.md)

Evidence · source_checked, derivation_checked

## [Combining directed cross power along a long-transient track](BURST-TRACK-001.md)

Choose the Fourier duration, weight cross power for a specified morphology and calibrate the maximum over track and intersite delay.

BURST-TRACK-001 · radiometry, seedless clustering, STAMP, stochtrack, long transients, delay mismatch

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md), [SGWB-ORF-001](SGWB-ORF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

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

## [Measuring multichannel coherence in a time-frequency neighborhood](NET-TFCOH-001.md)

Derive the finite-sample null for sample spectral coherence and distinguish a shared component from a sky-consistent transient.

NET-TFCOH-001 · multichannel time-frequency coherence, magnitude-squared coherence, coherence matrix, cross-spectral matrix, correlated instrumental line

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-TFCOH-001](FAIL-TFCOH-001.md)

Evidence · source_checked, derivation_checked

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

## [Directional multiscale analysis of extended image structures](TF-CURVELET-001.md)

Relate curvelet aspect ratio to local edge curvature and identify the assumptions needed to apply directional filtering to a strain spectrogram.

TF-CURVELET-001 · curvelet transform, parabolic scaling, directional frame, extended structure detection, edge sparsity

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

## [Voting and integrating along time-frequency curves](TF-HOUGH-001.md)

Compute a fixed-track count or line-integrated power and identify how thresholding, track mismatch and a search over curves alter its interpretation.

TF-HOUGH-001 · Hough transform, Radon transform, shift and sum, Hough number count, path-integrated detection statistic, unknown duration and bandwidth

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [BURST-TRACK-001](BURST-TRACK-001.md)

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

## [Marginal evidence and the most probable hidden track](TRACK-EVIDENCE-001.md)

Evaluate whether multiple nearly equal tracks or a single sharp track should dominate the scientific comparison.

TRACK-EVIDENCE-001 · sum-product recursion, forward algorithm, max-product, Viterbi, track evidence, path entropy

Prerequisites · [TRACK-HMM-001](TRACK-HMM-001.md)

Failure cases · [FAIL-SHARED-PREFIX-001](FAIL-SHARED-PREFIX-001.md)

Evidence · source_checked, derivation_checked

## [Tracking a wandering frequency under a physical transition model](TRACK-HMM-001.md)

Choose a state resolution and drift law, then test whether the transition probabilities describe the proposed signal population.

TRACK-HMM-001 · hidden Markov model, frequency random walk, drift time, partial coherence

Prerequisites · [CW-FSTAT-001](CW-FSTAT-001.md), [BURST-GRAPH-001](BURST-GRAPH-001.md)

Evidence · source_checked, derivation_checked

## [Calibrating a bank of admissible chirplet path lengths](TRACK-LENGTHBANK-001.md)

Compare complexity classes using null-percentile scores and derive why a second outer calibration remains necessary.

TRACK-LENGTHBANK-001 · best path statistic, length-restricted chirplet paths, minimum p-value, adaptive complexity

Prerequisites · [BURST-GRAPH-001](BURST-GRAPH-001.md)

Evidence · source_checked, derivation_checked

## [Global phase coherence versus a union of local chirplet subspaces](TRACK-LOCALPHASE-001.md)

Derive the effect of segment-by-segment complex amplitude fitting on a path projection, its null rank and its failure to reject phase resets.

TRACK-LOCALPHASE-001 · chirplet path pursuit, local amplitude profiling, piecewise coherent energy

Prerequisites · [TRACK-PHASEMISMATCH-001](TRACK-PHASEMISMATCH-001.md)

Evidence · source_checked, derivation_checked

## [When a bilinear time-frequency path approximates a coherent chirp likelihood](TRACK-MOYAL-001.md)

Separate the exact Wigner overlap from the replacement of a template distribution by a one-pixel ridge.

TRACK-MOYAL-001 · Moyal identity, chirplet likelihood, Wigner–Ville path integral

Prerequisites · [TF-RIDGE-001](TF-RIDGE-001.md)

Evidence · source_checked, derivation_checked

## [The distribution of a selected path and shared predecessor scores](TRACK-PATH-NULL-001.md)

Locate exactly where a fixed-path chi-square law ceases to describe the loudest terminal track.

TRACK-PATH-NULL-001 · Viterbi endpoint distribution, shared prefix, path covariance, winner selection

Prerequisites · [TRACK-HMM-001](TRACK-HMM-001.md), [STAT-TRIALS-001](STAT-TRIALS-001.md)

Failure cases · [FAIL-SHARED-PREFIX-001](FAIL-SHARED-PREFIX-001.md)

Evidence · source_checked, derivation_checked

## [Chirplet-chain frequency regularity and accumulated phase error](TRACK-PHASEMISMATCH-001.md)

Convert bounded frequency derivatives and grid quantization to a phase-mismatch bound for a coherent unknown chirp.

TRACK-PHASEMISMATCH-001 · best chirplet chain, phase mismatch, chirp-rate bank, frequency quantization

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked
