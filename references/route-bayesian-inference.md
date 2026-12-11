# Bayesian inference

Which priors, selection factors and likelihood support the posterior or model odds?

## [Resolved wavelet volume in coherent and independent glitch evidence](BAYES-ATOMVOLUME-001.md)

The coefficient of log network SNR counts locally measured atom parameters, conditional on a common fitted dimension and comparable maximum likelihoods.

BAYES-ATOMVOLUME-001 · BayesWave complexity scaling, Laplace Fisher wavelet volume

Prerequisites · [BAYES-GLITCH-001](BAYES-GLITCH-001.md), [BAYES-EVID-001](BAYES-EVID-001.md)

Evidence · source_checked, derivation_checked

## [Predictive likelihood with covariance learned from finite secondary data](BAYES-COVPRED-001.md)

Integrate a common uncertain covariance for one real primary, identify the resulting t scale and distinguish predictive conditioning from a fixed-covariance null law.

BAYES-COVPRED-001 · inverse Wishart predictive, Sellentin–Heavens likelihood, multivariate Student, training covariance uncertainty

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Evidence · source_checked, derivation_checked

## [Marginal evidence over atom count and exchangeable labels](BAYES-DIMENSION-001.md)

A proper count prior, normalized conditional atom measure and disjoint dimension sum specify a trans-dimensional waveform model.

BAYES-DIMENSION-001 · trans-dimensional evidence, RJMCMC, atom label permutations

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Evidence · source_checked, derivation_checked

## [Marginal likelihood, model odds and prior volume](BAYES-EVID-001.md)

Integrate a normalized likelihood over a proper model prior to obtain a predictive data density and convert its ratio to posterior model odds.

BAYES-EVID-001 · evidence, Bayes factor, posterior odds, marginal likelihood, Occam factor

Failure cases · [FAIL-ML-SUPPORT-001](FAIL-ML-SUPPORT-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Evidence for a coherent transient against independent detector glitches](BAYES-GLITCH-001.md)

Compare prior-predictive densities for a shared waveform and site-specific waveforms, including cases with zero geometric null energy.

BAYES-GLITCH-001 · BayesWave, signal versus glitch odds, coherent burst evidence

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Integration over nuisance parameters and the local volume of a fit](BAYES-INTNUIS-001.md)

Derive when profiled and integrated likelihoods have different rankings and identify the measure and dimensional factor needed to compare them.

BAYES-INTNUIS-001 · integrated likelihood, profile likelihood, Laplace volume, prior measure, nuisance elimination

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md), [STAT-DECISION-001](STAT-DECISION-001.md)

Failure cases · [FAIL-INDEPENDENT-LATENTS-001](FAIL-INDEPENDENT-LATENTS-001.md)

Evidence · source_checked, derivation_checked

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

## [Bounding evidence carried by a reported p-value](BAYES-PMEASURE-001.md)

Derive a Bayes-factor floor in a specified family of p-value distributions and distinguish it from posterior odds based on the full detector record.

BAYES-PMEASURE-001 · Sellke–Bayarri–Berger calibration, p-value to Bayes factor, point null, evidence bounds

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md), [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Posterior predictive discrepancies and their prior-predictive calibration](BAYES-PPC-001.md)

Determine which quantity a posterior predictive tail probability averages and why its frequency interpretation generally differs from a fixed-null p-value.

BAYES-PPC-001 · posterior predictive p-value, posterior predictive check, convex order, realized discrepancy

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Evidence · source_checked, derivation_checked

## [Recycling event posteriors into a population likelihood](BAYES-RECYCLE-001.md)

Reweight event-level posterior samples by a target-to-interim prior density ratio to recover a population marginal likelihood.

BAYES-RECYCLE-001 · hierarchical inference, importance sampling, hyperlikelihood, posterior recycling, prior reweighting

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Failure cases · [FAIL-BAYES-001](FAIL-BAYES-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Selection conditioning and Poisson population counts](BAYES-SELECT-001.md)

Distinguish event characterization, catalog shape inference conditional on the count, and joint rate inference with a thinned point process.

BAYES-SELECT-001 · detection efficiency, sensitive spacetime volume, selection function, rate marginalization, detected population

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Failure cases · [FAIL-BAYES-001](FAIL-BAYES-001.md), [FAIL-CHIRPMASS-001](FAIL-CHIRPMASS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Sharing a latent waveform across observations changes the evidence](BAYES-SHAREDLATENT-001.md)

Compare a mixture of conditional products with a product of marginal likelihoods and identify the coherence information lost by redrawing a shared latent signal.

BAYES-SHAREDLATENT-001 · random effects, shared nuisance parameters, mixture of products, population predictive likelihood, phase coherence

Prerequisites · [BAYES-INTNUIS-001](BAYES-INTNUIS-001.md)

Failure cases · [FAIL-INDEPENDENT-LATENTS-001](FAIL-INDEPENDENT-LATENTS-001.md)

Evidence · source_checked, derivation_checked

## [Joint predictive evidence for observations sharing one covariance](BAYES-SHAREDSCATTER-001.md)

Determine when multiplying individually marginalized likelihoods assigns the wrong joint probability to several bins or triggers.

BAYES-SHAREDSCATTER-001 · shared covariance posterior, matrix t predictive, off-source training reuse, conditional independence

Prerequisites · [BAYES-COVPRED-001](BAYES-COVPRED-001.md)

Evidence · source_checked, derivation_checked

## [Spline continuum and resonant-line uncertainty in a short-segment PSD](BAYES-SPECTRALLINES-001.md)

Separating broad and narrow spectral variation constrains a diagonal covariance model without identifying the excitation of an individual Fourier coefficient.

BAYES-SPECTRALLINES-001 · BayesLine, Lorentzian conditioning, spline spectral continuum

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md), [BAYES-DIMENSION-001](BAYES-DIMENSION-001.md)

Evidence · source_checked, derivation_checked

## [Combining a Gaussian-noise hypothesis with a transient-glitch null](BURST-MIXEDNULL-001.md)

Comparing a signal against a background mixture uses a weighted harmonic combination of pairwise Bayes factors and requires prevalence at the analysis entry point.

BURST-MIXEDNULL-001 · Gaussian noise gate, mixture null, BayesWave signal versus noise

Prerequisites · [BAYES-GLITCH-001](BAYES-GLITCH-001.md), [BURST-TRIGGERROC-001](BURST-TRIGGERROC-001.md)

Evidence · source_checked, derivation_checked

## [Transporting a follow-up score between detector configurations](BURST-TRIGGERROC-001.md)

Threshold transport requires the selected background score distribution and the upstream trigger rate as well as a population of recoverable signals.

BURST-TRIGGERROC-001 · per-trigger false alarm probability, BayesWave network efficiency

Prerequisites · [BURST-CONSISTENCY-001](BURST-CONSISTENCY-001.md), [STAT-SELECTED-001](STAT-SELECTED-001.md)

Evidence · source_checked, derivation_checked

## [Inferring overlapping sources with a joint amplitude fit](LISA-OVERLAP-001.md)

Use noise-weighted waveform overlap to quantify omitted-source bias, joint amplitude uncertainty and the identifiable power of a second source.

LISA-OVERLAP-001 · LISA global fit, source confusion, simultaneous signals, iterative subtraction, waveform overlap

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Neural posterior proposals, evidence and missing modes](ML-FLOW-001.md)

Use conditional flows and importance weights to reason about posterior accuracy and uncertainty under a specified likelihood.

ML-FLOW-001 · normalizing flows, DINGO, neural posterior estimation, importance sampling, effective sample size, uncertainty estimation, simulation-based calibration

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md), [FAIL-ML-SUPPORT-001](FAIL-ML-SUPPORT-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood from a probability flow and its dependence on the density being modeled](ML-FLOW-DENSITY-001.md)

Use the divergence sign and terminal density to derive a model likelihood, then determine whether it is the density ratio required for detection.

ML-FLOW-DENSITY-001 · probability flow likelihood, continuous change of variables, instantaneous change of variables

Prerequisites · [ML-REVERSE-SDE-001](ML-REVERSE-SDE-001.md)

Evidence · source_checked, derivation_checked

## [Data-dependent simulation-based calibration ranks](ML-SBC-001.md)

Construct a diagnostic that can detect a posterior estimator which ignores the measured strain.

ML-SBC-001 · posterior ranks, simulation-based calibration, SBC, joint likelihood diagnostic

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md)

Evidence · source_checked, derivation_checked

## [Fisher information after fitting nuisance amplitudes](PE-FISHER-001.md)

Identify local intrinsic-parameter information from waveform derivatives perpendicular to fitted amplitude directions and distinguish it from global estimation error.

PE-FISHER-001 · Fisher information, Schur complement, Cramér–Rao, nuisance parameters, projected Fisher matrix, local identifiability

Prerequisites · [CW-FSTAT-001](CW-FSTAT-001.md)

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md)

Evidence · source_checked, derivation_checked
