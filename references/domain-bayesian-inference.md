# bayesian-inference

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
