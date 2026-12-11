# Robust and adaptive statistics

What noise contamination, covariance training or scale nuisance can this test tolerate?

[Radial tails, conditional scales and contamination](syntheses-robust-scores-and-noise-uncertainty.md)

## [Predictive likelihood with covariance learned from finite secondary data](BAYES-COVPRED-001.md)

Integrate a common uncertain covariance for one real primary, identify the resulting t scale and distinguish predictive conditioning from a fixed-covariance null law.

BAYES-COVPRED-001 · inverse Wishart predictive, Sellentin–Heavens likelihood, multivariate Student, training covariance uncertainty

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Evidence · source_checked, derivation_checked

## [Joint predictive evidence for observations sharing one covariance](BAYES-SHAREDSCATTER-001.md)

Determine when multiplying individually marginalized likelihoods assigns the wrong joint probability to several bins or triggers.

BAYES-SHAREDSCATTER-001 · shared covariance posterior, matrix t predictive, off-source training reuse, conditional independence

Prerequisites · [BAYES-COVPRED-001](BAYES-COVPRED-001.md)

Evidence · source_checked, derivation_checked

## [Recursive least squares in a drifting witness model](NOISE-RLS-001.md)

Derive the memory and information matrix of an online transfer fit, and diagnose the effect of repeatedly using the current regressor in place of its history.

NOISE-RLS-001 · RLS, forgetting factor, adaptive filtering, nonstationary coupling

Prerequisites · [NOISE-CAUSAL-001](NOISE-CAUSAL-001.md)

Evidence · source_checked, derivation_checked

## [Calibrating a coherent gain with an estimated covariance](PROB-ADAPT-001.md)

Calibrate a rank-one complex gain, or the maximum of two gains sharing a fit, from the training size and overlap between training and scored vectors.

PROB-ADAPT-001 · adaptive matched filter, sample covariance, finite training, data reuse, internal studentization

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-ADAPT-001](FAIL-ADAPT-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Shape and scale in compound Gaussian noise](PROB-SCATTER-001.md)

Separate a random texture from detector covariance shape and identify which nuisance a robust scatter fit actually removes.

PROB-SCATTER-001 · compound Gaussian, spherically invariant random vector, Tyler scatter, M-estimator, robust covariance estimation, texture, elliptical distribution

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-SCATTER-001](FAIL-SCATTER-001.md), [FAIL-ADAPT-SHAPE-001](FAIL-ADAPT-SHAPE-001.md)

Evidence · source_checked, derivation_checked

## [Wishart training degrees of freedom and mean precision correction](PROB-WISHART-PRECISION-001.md)

Decide whether an estimated precision exists, whether its mean exists, and which multiplicative bias depends on real or complex data.

PROB-WISHART-PRECISION-001 · Wishart scatter, Hartlap factor, inverse covariance bias, sample centering

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md)

Evidence · source_checked, derivation_checked

## [Covariance from independent paired differences with unknown mean](RMT-PAIR-COV-001.md)

Eliminate an unknown common mean without giving a matrix concentration theorem dependent centered summands.

RMT-PAIR-COV-001 · paired difference covariance, unknown mean covariance, heavy-tailed features

Prerequisites · [RMT-SPECTRAL-ROBUST-001](RMT-SPECTRAL-ROBUST-001.md)

Evidence · source_checked, derivation_checked

## [Loss-specific covariance and precision oracles](RMT-SHRINK-ORACLE-001.md)

Derive two different optimal diagonal shrinkers in a fixed sample eigenbasis and locate when they coincide under inversion.

RMT-SHRINK-ORACLE-001 · rotation-equivariant covariance, precision shrinkage, Frobenius oracle

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md)

Evidence · source_checked, derivation_checked

## [Nonlinear bulk eigenvalue shrinkage via the Stieltjes boundary](RMT-SHRINK-SPECTRUM-001.md)

Connect a global empirical spectral distribution to covariance and precision coefficients under proportional growth.

RMT-SHRINK-SPECTRUM-001 · nonlinear shrinkage, Stieltjes transform, spectral deconvolution

Prerequisites · [RMT-SHRINK-ORACLE-001](RMT-SHRINK-ORACLE-001.md)

Evidence · source_checked, derivation_checked

## [Robust matrix means by spectral truncation](RMT-SPECTRAL-ROBUST-001.md)

Estimate a Hermitian mean under finite second matrix moment and identify the fourth-moment cost for covariance estimation.

RMT-SPECTRAL-ROBUST-001 · spectral truncation, matrix Catoni estimator, heavy-tailed covariance, matrix mean

Prerequisites · [RMT-BERNSTEIN-001](RMT-BERNSTEIN-001.md)

Evidence · source_checked, derivation_checked

## [Scale invariance and shape mismatch in adaptive coherence](STAT-ACE-001.md)

Separate primary and secondary noise levels in a fixed-subspace test and determine exactly which heterogeneity an angular statistic absorbs.

STAT-ACE-001 · adaptive coherence estimator, adaptive cosine estimator, ACE, partially homogeneous environment, CFAR ASD

Prerequisites · [STAT-KELLY-001](STAT-KELLY-001.md), [PROB-SCATTER-001](PROB-SCATTER-001.md)

Failure cases · [FAIL-ADAPT-SHAPE-001](FAIL-ADAPT-SHAPE-001.md)

Evidence · source_checked, derivation_checked

## [Contamination neighborhoods and a modulus of identifiability](STAT-CONTAMMOD-001.md)

Compute the exact overlap condition of contamination classes and turn it into a lower bound that persists with unlimited observations.

STAT-CONTAMMOD-001 · Huber contamination, modulus of continuity, robust minimax rate, neighborhood intersection

Prerequisites · [STAT-MINIMAX-001](STAT-MINIMAX-001.md), [INFO-LECAM-001](INFO-LECAM-001.md)

Evidence · source_checked, derivation_checked

## [Adaptive subspace detection with homogeneous or scaled training](STAT-KELLY-001.md)

Profile an unknown covariance jointly and distinguish Kelly, adaptive matched filter, and scale-invariant subspace scores.

STAT-KELLY-001 · Kelly detector, CFAR, adaptive matched subspace detector, adaptive coherence estimator, unknown covariance, homogeneous training, matrix CFAR

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md), [STAT-SUBSPACE-001](STAT-SUBSPACE-001.md)

Failure cases · [FAIL-SCATTER-001](FAIL-SCATTER-001.md), [FAIL-ADAPT-SHAPE-001](FAIL-ADAPT-SHAPE-001.md)

Evidence · source_checked, derivation_checked

## [Least-favorable noise models and minimax tests](STAT-MINIMAX-001.md)

Specify the uncertainty set and loss before interpreting likelihood clipping as a robust optimal test.

STAT-MINIMAX-001 · minimax detection, robust hypothesis testing, least-favorable distributions, Huber contamination, clipped likelihood ratio

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Locally optimal detection with heavy-tailed residuals](STAT-ROBUST-001.md)

Derive the score from the residual density and identify when clipping, downweighting or sign detection preserves weak-signal information.

STAT-ROBUST-001 · locally most powerful, non-Gaussian likelihood, Student t noise, location score, bounded influence, glitch-resistant matched filtering

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Score covariance and curvature under a working likelihood](STAT-SANDWICH-001.md)

Compute sampling uncertainty at a pseudo-true parameter and identify which conditions make a model-based score test miscalibrated.

STAT-SANDWICH-001 · Godambe information, sandwich covariance, quasi-likelihood, White information matrix test, model misspecification

Prerequisites · [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [A bounded-indicator test for robust two-point separation](STAT-SCHEFFE-001.md)

Convert density separation into a robust binomial contrast and identify the gap between a sufficient power condition and an exact impossibility threshold.

STAT-SCHEFFE-001 · Scheffé test, Yatracos set, contaminated two-point testing, bounded indicator

Prerequisites · [STAT-CONTAMMOD-001](STAT-CONTAMMOD-001.md)

Evidence · source_checked, derivation_checked

## [Detecting a signal subspace in deterministic interference](STAT-SUBSPACE-001.md)

Profile the same nuisance mean under both hypotheses, count the remaining signal directions, and calibrate the statistic for a known noise level or a fitted scalar variance.

STAT-SUBSPACE-001 · matched subspace detector, interference rejection, nested linear models, partial F-test

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-SUBSPACE-001](FAIL-SUBSPACE-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Fourier-domain Student likelihoods and signal-dependent reweighting](STAT-TFILTER-001.md)

Derive an iteratively reweighted matched filter from a frequency-local latent precision model and identify where candidate-dependent weighting enters its ranking.

STAT-TFILTER-001 · Student-t filter, latent precision, robust EM, iteratively reweighted least squares, PSD uncertainty

Prerequisites · [STAT-ROBUST-001](STAT-ROBUST-001.md), [DSP-WHITEN-001](DSP-WHITEN-001.md)

Evidence · source_checked, derivation_checked

## [Robust estimation by pairwise density tournaments](STAT-TOURNAMENT-001.md)

Trade metric entropy against pairwise separation to infer a model from contaminated observations without maximizing an unbounded likelihood.

STAT-TOURNAMENT-001 · Scheffé tournament, robust minimum-distance estimator, covering entropy

Prerequisites · [STAT-SCHEFFE-001](STAT-SCHEFFE-001.md)

Evidence · source_checked, derivation_checked

## [Energy-selected Gaussian training samples and conditional scatter bias](STAT-TRAIN-GATE-001.md)

Quantify the covariance target shift when secondary samples are retained only if their own whitened energy passes a cut.

STAT-TRAIN-GATE-001 · secondary data selection, training contamination, truncated chi-squared

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md)

Evidence · source_checked, derivation_checked
