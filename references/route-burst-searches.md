# Unmodelled transient searches

Which morphology survives event construction, background selection and glitch rejection?

[Coherent power and sparse burst odds](syntheses-coherent-power-and-sparse-burst-odds.md)

[Waveform freedom and signal-versus-glitch evidence](syntheses-morphology-information-identifiability.md)

## [Resolved wavelet volume in coherent and independent glitch evidence](BAYES-ATOMVOLUME-001.md)

The coefficient of log network SNR counts locally measured atom parameters, conditional on a common fitted dimension and comparable maximum likelihoods.

BAYES-ATOMVOLUME-001 · BayesWave complexity scaling, Laplace Fisher wavelet volume

Prerequisites · [BAYES-GLITCH-001](BAYES-GLITCH-001.md), [BAYES-EVID-001](BAYES-EVID-001.md)

Evidence · source_checked, derivation_checked

## [Marginal evidence over atom count and exchangeable labels](BAYES-DIMENSION-001.md)

A proper count prior, normalized conditional atom measure and disjoint dimension sum specify a trans-dimensional waveform model.

BAYES-DIMENSION-001 · trans-dimensional evidence, RJMCMC, atom label permutations

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Evidence · source_checked, derivation_checked

## [Evidence for a coherent transient against independent detector glitches](BAYES-GLITCH-001.md)

Compare prior-predictive densities for a shared waveform and site-specific waveforms, including cases with zero geometric null energy.

BAYES-GLITCH-001 · BayesWave, signal versus glitch odds, coherent burst evidence

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Inferring a signal in the presence of an overlapping glitch](BAYES-JOINTGLITCH-001.md)

Separate network-constrained signal structure from site-local transient structure in a joint model and propagate the uncertainty of glitch removal.

BAYES-JOINTGLITCH-001 · BayesWave, simultaneous signal and glitch, glitch subtraction, overlapping transient, waveform degeneracy

Prerequisites · [BAYES-GLITCH-001](BAYES-GLITCH-001.md), [NET-RECON-001](NET-RECON-001.md)

Evidence · source_checked, derivation_checked

## [Using an on-source noise posterior in a burst Bayes factor](BAYES-ONSOURCE-001.md)

An exact conditional expectation identity specifies which model supplies spectral weights and when a plug-in spectrum changes evidence.

BAYES-ONSOURCE-001 · joint spectral marginalization, Whittle determinant, on-source PSD

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [BAYES-INTNUIS-001](BAYES-INTNUIS-001.md)

Evidence · source_checked, derivation_checked

## [Spline continuum and resonant-line uncertainty in a short-segment PSD](BAYES-SPECTRALLINES-001.md)

Separating broad and narrow spectral variation constrains a diagonal covariance model without identifying the excitation of an individual Fourier coefficient.

BAYES-SPECTRALLINES-001 · BayesLine, Lorentzian conditioning, spline spectral continuum

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md), [BAYES-DIMENSION-001](BAYES-DIMENSION-001.md)

Evidence · source_checked, derivation_checked

## [Conditional excess power of a threshold-selected component](BURST-CLUSTEREXCESS-001.md)

Distinguish summed excess above a tile threshold from summed raw tile power and identify which selection preserves a Gamma law.

BURST-CLUSTEREXCESS-001 · selective cluster power, exponential overshoot, TFCLUSTERS energy veto

Prerequisites · [BURST-PERCOLATION-001](BURST-PERCOLATION-001.md)

Failure cases · [FAIL-CLUSTER-SHIFT-001](FAIL-CLUSTER-SHIFT-001.md)

Evidence · source_checked, derivation_checked

## [Testing burst consistency at the event and segment levels](BURST-CONSISTENCY-001.md)

Compare cluster energy cancellation across sites and segment-level auto-power imbalance, then calibrate the event selection and retained observing time.

BURST-CONSISTENCY-001 · X-Pipeline, median-tracking veto, auto-power difference, segment glitch flag

Prerequisites · [BURST-VETO-001](BURST-VETO-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Broadband delay coverage in a hierarchical long-transient search](BURST-DELAY-001.md)

Bound the loss from delay-grid spacing and check whether a reduced delay interval preserves all frequencies in a candidate.

BURST-DELAY-001 · PySTAMPAS, hierarchical clustering, phase mismatch, all-sky cross power, broadband delay ambiguity

Prerequisites · [BURST-TRACK-001](BURST-TRACK-001.md)

Evidence · source_checked, derivation_checked

## [Selecting an unmodelled burst search from its signal and glitch assumptions](BURST-DESIGN-001.md)

Choose the data representation, treatment of unknown sky and morphology, and glitch alternative before interpreting a burst candidate.

BURST-DESIGN-001 · Coherent WaveBurst, X-Pipeline, BayesWave, STAMP, seedless clustering, unknown duration, unknown bandwidth, unknown sky position, unmodelled transient

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md), [BURST-TRACK-001](BURST-TRACK-001.md)

Evidence · source_checked

## [Interpreting waveform-dependent burst sensitivity and rate limits](BURST-EXPOSURE-001.md)

Relate a per-pipeline injection threshold to an efficiency curve, a joint-search rule and the sensitive spacetime volume.

BURST-EXPOSURE-001 · O4a long-duration transients, cWB, PySTAMPAS, root-sum-square strain, waveform sensitivity, Poisson rate upper limit

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md), [BAYES-SELECT-001](BAYES-SELECT-001.md)

Evidence · source_checked, derivation_checked

## [Detecting weak tracks with a graph of admissible burst morphologies](BURST-GRAPH-001.md)

Use a longest-path recursion to cluster pixels with a morphology prior and calibrate the later coherent network ranking separately.

BURST-GRAPH-001 · dynamic programming, coherent WaveBurst, Wavegraph, graph-based clustering, path-integrated statistic, extended structure, weak track detection

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-SHARED-PREFIX-001](FAIL-SHARED-PREFIX-001.md)

Evidence · source_checked, derivation_checked

## [Seeded excursion components and minimum area](BURST-HYSTERESIS-001.md)

Derive the seed survival of a low-threshold noise component and identify the morphological constraints of HACR.

BURST-HYSTERESIS-001 · HACR, black and grey pixels, two-threshold clustering

Prerequisites · [BURST-PERCOLATION-001](BURST-PERCOLATION-001.md)

Evidence · source_checked, derivation_checked

## [Disjoint false-alarm allocations across correlated searches](BURST-INCREMENTAL-001.md)

Decompose a multi-resolution event probability into order-dependent increments and transform between survivor and original-population rates.

BURST-INCREMENTAL-001 · additional false alarm probability, HACR search bank, survivor conditioning

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked

## [Combining a Gaussian-noise hypothesis with a transient-glitch null](BURST-MIXEDNULL-001.md)

Comparing a signal against a background mixture uses a weighted harmonic combination of pairwise Bayes factors and requires prevalence at the analysis entry point.

BURST-MIXEDNULL-001 · Gaussian noise gate, mixture null, BayesWave signal versus noise

Prerequisites · [BAYES-GLITCH-001](BAYES-GLITCH-001.md), [BURST-TRIGGERROC-001](BURST-TRIGGERROC-001.md)

Evidence · source_checked, derivation_checked

## [Noise component counts from site occupation and lattice perimeter](BURST-PERCOLATION-001.md)

Use site percolation to calculate the mean density of finite clusters under independent thresholded pixels.

BURST-PERCOLATION-001 · lattice animal, site occupation, component count, site perimeter

Prerequisites · [BURST-POWER-001](BURST-POWER-001.md)

Failure cases · [FAIL-CLUSTER-SHIFT-001](FAIL-CLUSTER-SHIFT-001.md)

Evidence · source_checked, derivation_checked

## [Calibrating excess power in a fixed time–frequency tile](BURST-POWER-001.md)

Count independent real quadratures in a prescribed tile and use the projected signal norm to predict detection probability.

BURST-POWER-001 · excess power, time-frequency volume, burst tile, noncentral chi-square, energy detector

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [DSP-PSD-001](DSP-PSD-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Orientation moments and equivalent burst range](BURST-RANGE-001.md)

Convert a direction-dependent horizon into a rate-weighted volume under an explicit orientation, spatial and selection model.

BURST-RANGE-001 · horizon distance, orientation-averaged range, burst standard candle

Prerequisites · [PHY-FLUX-001](PHY-FLUX-001.md)

Evidence · source_checked, derivation_checked

## [Time-slide background variance from reused single-site triggers](BURST-SLIDES-001.md)

Distinguish additional shifted coincidences from independent noise exposure, and derive the variance floor in a fixed-bin model.

BURST-SLIDES-001 · time slides, coincidence background, variance saturation

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked

## [Combining directed cross power along a long-transient track](BURST-TRACK-001.md)

Choose the Fourier duration, weight cross power for a specified morphology and calibrate the maximum over track and intersite delay.

BURST-TRACK-001 · radiometry, seedless clustering, STAMP, stochtrack, long transients, delay mismatch

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md), [SGWB-ORF-001](SGWB-ORF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Transporting a follow-up score between detector configurations](BURST-TRIGGERROC-001.md)

Threshold transport requires the selected background score distribution and the upstream trigger rate as well as a population of recoverable signals.

BURST-TRIGGERROC-001 · per-trigger false alarm probability, BayesWave network efficiency

Prerequisites · [BURST-CONSISTENCY-001](BURST-CONSISTENCY-001.md), [STAT-SELECTED-001](STAT-SELECTED-001.md)

Evidence · source_checked, derivation_checked

## [Comparing null energy with its detector-diagonal contribution](BURST-VETO-001.md)

Measure cancellation of a coincident transient against a baseline retaining its individual detector powers.

BURST-VETO-001 · incoherent energy, glitch consistency, null-to-incoherent ratio, X-Pipeline

Prerequisites · [NET-NULL-001](NET-NULL-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Shared-support polarization wavelets and the ellipticity restriction](NET-POLATOMS-001.md)

Linking atom supports preserves a common morphology while allowing frequency-dependent polarization ratios; observational discrimination depends on the network metric.

NET-POLATOMS-001 · relaxed polarization, BayesWave elliptical polarization, shared wavelet support

Prerequisites · [NET-CONSTRAINT-001](NET-CONSTRAINT-001.md), [NET-RANK-001](NET-RANK-001.md)

Failure cases · [FAIL-POLAVERAGE-001](FAIL-POLAVERAGE-001.md)

Evidence · source_checked, derivation_checked

## [Voting and integrating along time-frequency curves](TF-HOUGH-001.md)

Compute a fixed-track count or line-integrated power and identify how thresholding, track mismatch and a search over curves alter its interpretation.

TF-HOUGH-001 · Hough transform, Radon transform, shift and sum, Hough number count, path-integrated detection statistic, unknown duration and bandwidth

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md), [BURST-TRACK-001](BURST-TRACK-001.md)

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
