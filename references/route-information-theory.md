# Information theory and limits

Which distinguishability, reconstruction or compression bound applies to the measured experiment?

## [Hypercube lower bounds for recovery of many components](INFO-ASSOUAD-001.md)

Decompose a multicomponent estimation loss into coordinate decisions and sum the irreducible ambiguities of neighboring signal models.

INFO-ASSOUAD-001 · Assouad lemma, Hamming risk, hypercube lower bound, multi-component identifiability

Prerequisites · [INFO-LECAM-001](INFO-LECAM-001.md)

Evidence · source_checked, derivation_checked

## [The information bottleneck and predictive distortion](INFO-BOTTLENECK-001.md)

Optimize a stochastic compressor for a specified relevance variable and identify the induced distortion between the predictive distributions it merges.

INFO-BOTTLENECK-001 · information bottleneck, predictive compression, Blahut–Arimoto updates

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Optimal exponential error decay and the tilted experiment](INFO-CHERNOFF-001.md)

Derive an iid binary testing exponent and distinguish it from finite-experiment power or an asymmetric fixed-size limit.

INFO-CHERNOFF-001 · Chernoff information, tilted distribution, Bayes error exponent, Bhattacharyya bound

Prerequisites · [INFO-RENYI-001](INFO-RENYI-001.md)

Evidence · source_checked, derivation_checked

## [Conditional information and measurements that become useful together](INFO-CMI-001.md)

Quantify the incremental information from a second detector or representation after the first and distinguish redundancy from marginal independence.

INFO-CMI-001 · conditional mutual information, chain rule, synergistic observations, joint measurement

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Ordering full and compressed statistical experiments](INFO-DEFICIENCY-001.md)

Construct parameter-independent reconstruction kernels and bound the cost of a representation uniformly across bounded decision losses.

INFO-DEFICIENCY-001 · Blackwell ordering, Le Cam deficiency, randomization criterion, Markov kernel, comparison of experiments

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Quadratic-mean differentiability and the Gaussian local experiment](INFO-DQM-001.md)

Identify when local waveform or noise changes admit a finite score and an information-limited root-n experiment.

INFO-DQM-001 · differentiability in quadratic mean, Hellinger tangent, local asymptotic normality, contiguity

Prerequisites · [INFO-HELLINGER-001](INFO-HELLINGER-001.md), [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [Packing bounds for waveform or sky identification](INFO-FANO-001.md)

Compare the information in a family of predicted measurements to the logarithm of the number of resolvable target alternatives.

INFO-FANO-001 · Fano inequality, metric packing, minimax localization, multiple-hypothesis identification

Prerequisites · [INFO-LECAM-001](INFO-LECAM-001.md), [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Hellinger affinity for accumulating weak independent evidence](INFO-HELLINGER-001.md)

Use multiplicative overlap to bound testing error without requiring an integrable likelihood ratio squared.

INFO-HELLINGER-001 · Hellinger distance, Bhattacharyya coefficient, affinity, product measures

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Information about a binary label and the Jensen–Shannon divergence](INFO-JS-001.md)

Convert expected optimal label log loss into a prior-weighted divergence and detect misleading dependence on injected class prevalence.

INFO-JS-001 · Jensen–Shannon divergence, Shannon entropy, conditional entropy, classification log loss

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Two-point and mixture lower bounds for reconstruction](INFO-LECAM-001.md)

Turn estimation loss into binary testing risk and construct a separated parameter pair or pair of priors that is difficult to distinguish.

INFO-LECAM-001 · Le Cam two-point method, method of two fuzzy hypotheses, minimax estimation, indistinguishable parameters

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Local statistical distance and waveform identifiability](INFO-METRIC-001.md)

Compute a Fisher metric in normalized model coordinates and distinguish a local degeneracy from a global ambiguity.

INFO-METRIC-001 · information geometry, KL curvature, Fisher–Rao metric, local identifiability, variational inference, natural gradient

Prerequisites · [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [A rate–distortion budget for waveform compression](INFO-RATEDIST-001.md)

Relate a bit budget to achievable mean-square fidelity and identify directions that an optimal distortion code discards entirely.

INFO-RATEDIST-001 · rate distortion, reverse water filling, Gaussian source coding, quantization

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Remote source coding and irreducible measurement error](INFO-REMOTE-001.md)

Split expected target reconstruction error into a measurement floor and a rate-limited encoding loss on the conditional mean.

INFO-REMOTE-001 · indirect rate distortion, remote source coding, compress and estimate, conditional mean, orthogonality principle

Prerequisites · [INFO-RATEDIST-001](INFO-RATEDIST-001.md)

Evidence · source_checked, derivation_checked

## [Rényi orders as likelihood-ratio moments](INFO-RENYI-001.md)

Choose a divergence order according to the likelihood tails, overlap or catastrophic density-ratio bound relevant to the scientific decision.

INFO-RENYI-001 · Rényi divergence, chi-squared divergence, essential supremum, likelihood moments

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Joint mean and covariance compression in a Gaussian network](INFO-SCORECOMP-001.md)

Form the linear-plus-quadratic statistic for parameters affecting both signal and noise and convert the real Fisher weights to proper-complex bins.

INFO-SCORECOMP-001 · generalized Gaussian score compression, quadratic estimator, massive optimal data compression, MOPED

Prerequisites · [ML-SCORE-001](ML-SCORE-001.md), [STAT-GAUSS-001](STAT-GAUSS-001.md)

Evidence · source_checked, derivation_checked

## [Prior-averaged information bounds for biased estimators](INFO-VANTREES-001.md)

Bound a population-averaged squared reconstruction error using prior and data information and track the boundary term that makes the inequality work.

INFO-VANTREES-001 · van Trees inequality, Bayesian Cramér–Rao bound, Bayes risk, prior Fisher information

Prerequisites · [INFO-DQM-001](INFO-DQM-001.md)

Evidence · source_checked, derivation_checked

## [Observable likelihood ratios from latent simulation traces](ML-JOINTRATIO-001.md)

Identify the reference distribution under which regressing a latent likelihood ratio yields the marginal detector likelihood ratio.

ML-JOINTRATIO-001 · joint likelihood ratio, neural ratio estimation, ROLR, simulator traces

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Local score compression and information hidden in a simulator](ML-SCORE-001.md)

Project a complete-data score into the detector observables and determine which first-order parameter changes it can distinguish.

ML-SCORE-001 · SALLY, SALLINO, score compression, missing information, neural sufficient statistics

Prerequisites · [INFO-METRIC-001](INFO-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Fisher information after fitting nuisance amplitudes](PE-FISHER-001.md)

Identify local intrinsic-parameter information from waveform derivatives perpendicular to fitted amplitude directions and distinguish it from global estimation error.

PE-FISHER-001 · Fisher information, Schur complement, Cramér–Rao, nuisance parameters, projected Fisher matrix, local identifiability

Prerequisites · [CW-FSTAT-001](CW-FSTAT-001.md)

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md)

Evidence · source_checked, derivation_checked

## [A finite template bank under a random metric embedding](RMT-JL-BANK-001.md)

Bound simultaneous pairwise template distortion and distinguish this event from calibration over noise draws.

RMT-JL-BANK-001 · Johnson–Lindenstrauss, sparse random projection, finite bank embedding

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md)

Evidence · source_checked, derivation_checked

## [Exact Gaussian detection information after a linear sketch](RMT-SKETCH-POWER-001.md)

Compute the noncentrality surviving a fixed sketch, including the induced covariance, and expose when template distance preservation is insufficient.

RMT-SKETCH-POWER-001 · sketched detection power, projection sufficiency, row space information

Prerequisites · [RMT-JL-BANK-001](RMT-JL-BANK-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked

## [How much detection information survives projection?](STAT-INFO-001.md)

Bound the attainable power and identify sufficient statistics and indistinguishable alternatives before choosing a ranking.

STAT-INFO-001 · sufficiency, identifiability, total variation, binary testing bound, Kullback–Leibler divergence, data-processing inequality, detection limits

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Evidence · source_checked, derivation_checked

## [Least-favorable noise models and minimax tests](STAT-MINIMAX-001.md)

Specify the uncertainty set and loss before interpreting likelihood clipping as a robust optimal test.

STAT-MINIMAX-001 · minimax detection, robust hypothesis testing, least-favorable distributions, Huber contamination, clipped likelihood ratio

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked
