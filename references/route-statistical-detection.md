# Statistical detection theory

Which null, alternative, nuisance family and search design justify the ranking?

## [Predictive likelihood with covariance learned from finite secondary data](BAYES-COVPRED-001.md)

Integrate a common uncertain covariance for one real primary, identify the resulting t scale and distinguish predictive conditioning from a fixed-covariance null law.

BAYES-COVPRED-001 · inverse Wishart predictive, Sellentin–Heavens likelihood, multivariate Student, training covariance uncertainty

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Evidence · source_checked, derivation_checked

## [Foreground–background point-process rates from ranked candidates](CBC-MARKRATE-001.md)

Convert a distribution of selected candidate scores into signal and background count inference while retaining the distinction between event odds and a noise tail.

CBC-MARKRATE-001 · astrophysical probability, marked Poisson mixture, foreground count

Prerequisites · [CBC-SUBSETRANK-001](CBC-SUBSETRANK-001.md), [BAYES-SELECT-001](BAYES-SELECT-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood ranking with detector participation and censored SNRs](CBC-SUBSETRANK-001.md)

Use the identities of operating and triggered instruments as part of a candidate's mark while integrating over shared source geometry.

CBC-SUBSETRANK-001 · GstLAL likelihood ratio, detector subset, censored network triggers

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md), [CBC-BANDCHI-001](CBC-BANDCHI-001.md)

Evidence · source_checked, derivation_checked

## [Profiling real linear amplitudes at a fixed phase model](CW-FSTAT-001.md)

Compute a rank-aware F-statistic by projecting the real strain coordinates onto the linear amplitude space of fixed waveforms.

CW-FSTAT-001 · F-statistic, amplitude maximization, continuous-wave detection, matched subspace, generalized likelihood ratio

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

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

## [Cross power with uncertain independent detector variances](SGWB-SCORE-001.md)

Separate covariance-likelihood terms, derive the local cross-power score after accounting for unknown auto-noise, and identify an exact instrumental common-mode degeneracy.

SGWB-SCORE-001 · stochastic cross-correlation, efficient score, covariance confounding, common-mode instrumental noise

Prerequisites · [SGWB-MARG-001](SGWB-MARG-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Scale invariance and shape mismatch in adaptive coherence](STAT-ACE-001.md)

Separate primary and secondary noise levels in a fixed-subspace test and determine exactly which heterogeneity an angular statistic absorbs.

STAT-ACE-001 · adaptive coherence estimator, adaptive cosine estimator, ACE, partially homogeneous environment, CFAR ASD

Prerequisites · [STAT-KELLY-001](STAT-KELLY-001.md), [PROB-SCATTER-001](PROB-SCATTER-001.md)

Failure cases · [FAIL-ADAPT-SHAPE-001](FAIL-ADAPT-SHAPE-001.md)

Evidence · source_checked, derivation_checked

## [Predictive likelihoods for anytime-valid evidence](STAT-ANYTIME-001.md)

Construct an optional-stopping guarantee from predictable densities and identify why a running composite-null e-process can lack the martingale property itself.

STAT-ANYTIME-001 · e-process, Ville inequality, test martingale, anytime p-value, confidence sequence

Prerequisites · [STAT-SPLITLR-001](STAT-SPLITLR-001.md)

Failure cases · [FAIL-ADAPTIVE-NUMERATOR-001](FAIL-ADAPTIVE-NUMERATOR-001.md)

Evidence · source_checked, derivation_checked

## [Berk–Jones tail-count likelihood scans](STAT-BJ-001.md)

Profile a binomial excess probability at each cut and compare the resulting divergence with a quadratic count score.

STAT-BJ-001 · Berk–Jones statistic, one-sided binomial deviance, empirical likelihood scan

Prerequisites · [STAT-HC-001](STAT-HC-001.md)

Failure cases · [FAIL-REPEATED-PVALUES-001](FAIL-REPEATED-PVALUES-001.md)

Evidence · source_checked, derivation_checked

## [Conditioning out a common rate in on/off transient counts](STAT-CONDRATE-001.md)

Use a Poisson sufficient statistic to eliminate the shared nuisance rate exactly and quantify which scale information conditioning sacrifices.

STAT-CONDRATE-001 · conditional Poisson test, on/off counts, exposure ratio, similar test

Prerequisites · [STAT-UMPU-001](STAT-UMPU-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood-ratio geometry at boundaries and singularities](STAT-CONE-001.md)

Derive the local null statistic from a difference of Gaussian distances to feasible tangent cones and locate failures of parameter-counting rules.

STAT-CONE-001 · tangent-cone LRT, chi-bar-square, Chernoff regularity, boundary testing, singular likelihood

Prerequisites · [INFO-DQM-001](INFO-DQM-001.md)

Evidence · source_checked, derivation_checked

## [Contamination neighborhoods and a modulus of identifiability](STAT-CONTAMMOD-001.md)

Compute the exact overlap condition of contamination classes and turn it into a lower bound that persists with unlimited observations.

STAT-CONTAMMOD-001 · Huber contamination, modulus of continuity, robust minimax rate, neighborhood intersection

Prerequisites · [STAT-MINIMAX-001](STAT-MINIMAX-001.md), [INFO-LECAM-001](INFO-LECAM-001.md)

Evidence · source_checked, derivation_checked

## [A likelihood scan with a persistent unknown change time](STAT-CUSUM-001.md)

Recover the CUSUM recursion from a maximum over change times and specify the minimax delay and false-alarm criteria.

STAT-CUSUM-001 · Page CUSUM, quickest change detection, Lorden delay, average run length

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Which likelihood test is optimal for a waveform family?](STAT-DECISION-001.md)

Choose a rejection region by specifying the size constraint, alternative family, nuisance symmetry and loss.

STAT-DECISION-001 · Neyman–Pearson lemma, UMP test, monotone likelihood ratio, composite hypotheses, invariant test, generalized likelihood-ratio test, Bayesian hypothesis testing

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked

## [Clustered exceedances and the extremal index](STAT-EXTINDEX-001.md)

Count rare clusters from the no-exceedance probability and distinguish clustered extremes from a change in the one-point tail.

STAT-EXTINDEX-001 · extremal index, compound Poisson limit, effective trials, cluster arrival rate

Prerequisites · [STAT-EXTREME-001](STAT-EXTREME-001.md)

Evidence · source_checked, derivation_checked

## [Extreme values and level crossings in a searched statistic](STAT-EXTREME-001.md)

Estimate which assumptions connect a finite search maximum, fitted block maxima and an excursion of a smooth random field.

STAT-EXTREME-001 · extreme-value theory, Gumbel, Fréchet, Weibull, random field theory, look-elsewhere effect, rare-event calibration, Davies bound, upcrossings, distromax

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Failure cases · [FAIL-EXTREME-001](FAIL-EXTREME-001.md)

Evidence · source_checked, derivation_checked

## [False discoveries across a prespecified family of searches](STAT-FDR-001.md)

Control the expected fraction of mistaken rejections or the chance of any mistake using valid p-values for the complete individual searches.

STAT-FDR-001 · false discovery rate, Benjamini–Hochberg, multiple-hypothesis testing, familywise error rate, Bonferroni, catalog selection

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked

## [Estimating extremal clustering from interexceedance gaps](STAT-GAPS-001.md)

Infer within-cluster and between-cluster time scales from the scaled gap law, and diagnose the threshold and run parameter used to decluster.

STAT-GAPS-001 · intervals estimator, Ferro–Segers, K-gaps, threshold declustering

Prerequisites · [STAT-EXTINDEX-001](STAT-EXTINDEX-001.md)

Evidence · source_checked, derivation_checked

## [Proper complex Gaussian network likelihood](STAT-GAUSS-001.md)

Whiten multichannel Fourier coefficients using their finite-bin covariance and distinguish a complex variance from either quadrature variance.

STAT-GAUSS-001 · spectral covariance, proper complex normal, Mahalanobis norm, correlated-noise Whittle likelihood

Failure cases · [FAIL-CSD-001](FAIL-CSD-001.md), [FAIL-COV-001](FAIL-COV-001.md), [FAIL-FFT-DOF-001](FAIL-FFT-DOF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Higher criticism for a weak aggregate departure](STAT-HC-001.md)

Detect an excess of modest one-sided significances by standardizing tail counts across thresholds.

STAT-HC-001 · higher criticism, standardized empirical process, global null, rare weak mixtures

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Failure cases · [FAIL-REPEATED-PVALUES-001](FAIL-REPEATED-PVALUES-001.md)

Evidence · source_checked, derivation_checked

## [Incidental means can make a profiled noise variance inconsistent](STAT-INCIDENTAL-001.md)

Count the residual degrees of freedom when every added segment also contributes a new nuisance parameter with limited information.

STAT-INCIDENTAL-001 · Neyman–Scott problem, incidental parameters, restricted likelihood, degrees-of-freedom bias

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [How much detection information survives projection?](STAT-INFO-001.md)

Bound the attainable power and identify sufficient statistics and indistinguishable alternatives before choosing a ranking.

STAT-INFO-001 · sufficiency, identifiability, total variation, binary testing bound, Kullback–Leibler divergence, data-processing inequality, detection limits

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Evidence · source_checked, derivation_checked

## [Adaptive subspace detection with homogeneous or scaled training](STAT-KELLY-001.md)

Profile an unknown covariance jointly and distinguish Kelly, adaptive matched filter, and scale-invariant subspace scores.

STAT-KELLY-001 · Kelly detector, CFAR, adaptive matched subspace detector, adaptive coherence estimator, unknown covariance, homogeneous training, matrix CFAR

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md), [STAT-SUBSPACE-001](STAT-SUBSPACE-001.md)

Failure cases · [FAIL-SCATTER-001](FAIL-SCATTER-001.md), [FAIL-ADAPT-SHAPE-001](FAIL-ADAPT-SHAPE-001.md)

Evidence · source_checked, derivation_checked

## [Signed matched filter for a prescribed real waveform](STAT-MATCH-001.md)

Derive the signed fixed-template SNR, its simple-hypothesis likelihood ratio and its physical discrete normalization.

STAT-MATCH-001 · matched filter, optimal SNR, Gaussian shift test, known waveform, noise-weighted inner product

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-CSD-001](FAIL-CSD-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Least-favorable noise models and minimax tests](STAT-MINIMAX-001.md)

Specify the uncertainty set and loss before interpreting likelihood clipping as a robust optimal test.

STAT-MINIMAX-001 · minimax detection, robust hypothesis testing, least-favorable distributions, Huber contamination, clipped likelihood ratio

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Efficient weak-signal scores in a nuisance tangent space](STAT-NUISCORE-001.md)

Remove nuisance directions from a weak-signal score and recognize when an astrophysical perturbation can be reproduced to first order by changing the noise model.

STAT-NUISCORE-001 · efficient score, score test, local power, Schur complement, nuisance tangent space, local asymptotic normality

Prerequisites · [STAT-ROBUST-001](STAT-ROBUST-001.md), [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [Exact group-orbit tests and random transformations](STAT-ORBIT-001.md)

Use invariance under the entire null transformation group to justify a conditional rank and distinguish finite resampling resolution from detector livetime.

STAT-ORBIT-001 · permutation tests, group invariance, orbit conditioning, random sign flips, randomization test

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Local asymptotic relative efficiency of competing weak-signal scores](STAT-PITMAN-001.md)

Compare sample sizes at fixed local power using slope-to-noise ratios and distinguish this criterion from a global FAR claim.

STAT-PITMAN-001 · Pitman asymptotic relative efficiency, efficacy, local power, sign test

Prerequisites · [INFO-DQM-001](INFO-DQM-001.md), [STAT-ROBUST-001](STAT-ROBUST-001.md)

Evidence · source_checked, derivation_checked

## [Tail extrapolation from scores above a threshold](STAT-POT-001.md)

Separate the rate of reaching a threshold, the conditional excess distribution and the transfer from sample tails to event false alarms.

STAT-POT-001 · peaks over threshold, generalized Pareto distribution, return level, threshold stability

Prerequisites · [STAT-EXTINDEX-001](STAT-EXTINDEX-001.md)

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

## [Selective likelihood after a candidate or model is chosen](STAT-SELECTED-001.md)

Condition on the reporting event and retain information among its possible outcomes to estimate a selected signal parameter.

STAT-SELECTED-001 · post-selection inference, selective likelihood, data carving, truncated Gaussian pivot

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [A sequential GLR for unknown onset and amplitude](STAT-SEQGLR-001.md)

Profile a shared parameter over each candidate segment and quantify the role of window length, independent training and continuous monitoring.

STAT-SEQGLR-001 · sequential generalized likelihood ratio, window-limited CUSUM, scan statistic, unknown postchange mean

Prerequisites · [STAT-CUSUM-001](STAT-CUSUM-001.md), [STAT-MATCH-001](STAT-MATCH-001.md)

Failure cases · [FAIL-ADAPTIVE-NUMERATOR-001](FAIL-ADAPTIVE-NUMERATOR-001.md)

Evidence · source_checked, derivation_checked

## [Bayesian change times and the Shiryaev–Roberts limit](STAT-SHIRT-001.md)

Distinguish posterior odds, the zero-hazard rescaled recursion and the false-alarm risks appropriate to each stopping rule.

STAT-SHIRT-001 · Shiryaev posterior odds, geometric hazard, Shiryaev–Roberts, Pollak delay

Prerequisites · [STAT-CUSUM-001](STAT-CUSUM-001.md)

Evidence · source_checked, derivation_checked

## [The rare–weak Gaussian mixture detection boundary](STAT-SPARSEBOUND-001.md)

Locate the sparsity and amplitude regimes in which no global test works and identify when tail aggregation outperforms a maximum.

STAT-SPARSEBOUND-001 · Ingster–Donoho–Jin boundary, sparse mixture detection, second moment method, detection boundary

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Failure cases · [FAIL-REPEATED-PVALUES-001](FAIL-REPEATED-PVALUES-001.md)

Evidence · source_checked, derivation_checked

## [Split likelihood ratios with a composite null](STAT-SPLITLR-001.md)

Protect a finite-sample test against overfitting by fitting a normalized predictive alternative independently of the evaluation sample.

STAT-SPLITLR-001 · universal inference, split likelihood ratio, cross-fit e-value, composite null

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Failure cases · [FAIL-ADAPTIVE-NUMERATOR-001](FAIL-ADAPTIVE-NUMERATOR-001.md)

Evidence · source_checked, derivation_checked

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

## [Calibration after searching over response hypotheses](STAT-TRIALS-001.md)

Account for dependence and selection when a fixed-sky statistic is optimized over sky, time or morphology.

STAT-TRIALS-001 · look elsewhere effect, multiple trials, sky scan, false alarm probability

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-TRIALS-001](FAIL-TRIALS-001.md), [FAIL-EXTREME-001](FAIL-EXTREME-001.md)

Evidence · source_checked, derivation_checked, numerical_tested, real_data_tested

## [Unbiased two-sided tests in a conditional exponential family](STAT-UMPU-001.md)

Solve two moment constraints to allocate size between tails and obtain uniform power optimality within the unbiased class.

STAT-UMPU-001 · UMP unbiased, UMPU, two-sided exponential family test, similarity

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked
