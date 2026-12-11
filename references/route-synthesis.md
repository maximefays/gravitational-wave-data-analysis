# Cross-disciplinary synthesis

Which mathematical equivalence survives a change of measurement, prior or noise model?

## Scientific syntheses

- [Which array-design certificate bounds a real-time gravity residual?](syntheses-array-design-and-delayed-gravity-prediction.md)
- [Which coherent subspace score follows from the noise experiment?](syntheses-coherent-and-adaptive-subspace-likelihoods.md)
- [When coherent excess power and sparse burst evidence reverse an event ranking](syntheses-coherent-power-and-sparse-burst-odds.md)
- [Which spectral guarantee protects a detector?](syntheses-covariance-spectra-and-detection.md)
- [Which learned output preserves evidence for a weak burst?](syntheses-learned-evidence-and-reconstruction.md)
- [Which waveform restrictions identify an astrophysical signal?](syntheses-morphology-information-identifiability.md)
- [From one network coefficient to a catalog of selected candidates](syntheses-network-conditioning-from-bin-to-catalog.md)
- [Three mechanisms that generate a heavy-tailed burst score](syntheses-robust-scores-and-noise-uncertainty.md)
- [What a ridge, a path and a segmentation score measure](syntheses-weak-tracks-in-time-frequency-images.md)
- [Transporting a ranking, a prevalence estimate and a prediction set](syntheses-what-a-population-shift-changes.md)
- [Wiener subtraction as inference on a partially observed physical field](syntheses-wiener-gaussian-field-and-sensor-design.md)

## Reusable reasoning patterns

- [Diagnose identifiability on the measured space](reasoning-patterns-diagnose-identifiability.md)
- [Decompose the experiment before choosing a statistic](reasoning-patterns-identify-the-experiment.md)
- [Generalize a time-frequency statistic one assumption at a time](reasoning-patterns-relax-one-assumption-in-a-track-search.md)
- [Falsify an improvement claim at a fixed scientific target](reasoning-patterns-test-a-claimed-improvement.md)
- [Transfer a result by matching experiments](reasoning-patterns-transfer-and-falsify.md)

## Method comparisons

- [Which neural objective answers the waveform question?](method-comparisons-neural-waveform-objectives.md)
- [Three statistics for the same transient](method-comparisons-profile-null-veto.md)

## Edition-specific discrepancies

- [The varying Gaussian normalization in the BayesLine PSD fit](conflicting-results-bayesline-psd-normalization.md)
- [Sample coherence in the Covas et al. arXiv v1 display](conflicting-results-covas-segment-averaging.md)
- [Candidate index error in the variance of null energy minus incoherent energy](conflicting-results-eq44-variance.md)
- [The second law in the minimax saddle inequality](conflicting-results-fauss-saddle-pair.md)
- [A period of one time-frequency bin can change another bin's sign](conflicting-results-macquet-delay-period.md)
- [Scoring the SNR-variability fit in Mohanty et al.](conflicting-results-mohanty-penalized-ranking.md)
- [One-sided power for a specified signal polarity](conflicting-results-scharf-friedlander-one-sided-power.md)
- [Redshift example in Sathyaprakash and Schutz](conflicting-results-source-and-detector-mass.md)
- [Burst amplitude beside a squared norm in Sutton's technical note](conflicting-results-sutton-burst-strain-norm.md)
- [The missing zero direction at the last nonzero singular value](conflicting-results-yu-ambient-gram-gap.md)

## Open research questions

- [Does phase coverage change which weak broadband clusters survive a hierarchical search?](frontier-broadband-cluster-calibration.md)
- [A summary for a family of noise and signal comparisons](frontier-conditional-compression-for-bursts.md)
- [Defining a physical-site glitch alternative with correlated noise](frontier-correlated-site-glitch-veto.md)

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

## [Block coherence of a projected signal dictionary](INV-BLOCK-COHERENCE-001.md)

Check whether competing waveform subspaces can be separated after applying the network response and whitening.

INV-BLOCK-COHERENCE-001 · block coherence, subcoherence, group sparse dictionary, joint polarization blocks

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md), [INV-SPARSE-001](INV-SPARSE-001.md)

Evidence · source_checked, derivation_checked

## [Greedy selection of an entire waveform subspace](INV-BLOCK-PURSUIT-001.md)

Derive block correlation selection and distinguish exact noiseless recovery from sequential false alarms in noise.

INV-BLOCK-PURSUIT-001 · block orthogonal matching pursuit, BOMP, mixed l2,1 minimization, group selection

Prerequisites · [INV-BLOCK-COHERENCE-001](INV-BLOCK-COHERENCE-001.md)

Evidence · source_checked, derivation_checked

## [Block uncertainty between two waveform representations](INV-BLOCK-UNCERTAINTY-001.md)

Bound simultaneous group sparsity in two orthonormal bases to test whether shared morphology is physically discriminating.

INV-BLOCK-UNCERTAINTY-001 · block uncertainty relation, morphological component analysis, dual sparsity

Prerequisites · [INV-BLOCK-COHERENCE-001](INV-BLOCK-COHERENCE-001.md)

Evidence · source_checked, derivation_checked

## [What missing rows or disconnected observations imply for low-rank completion](INV-COMPLETE-001.md)

Check whether the acquisition mask permits identifying unobserved matrix entries before interpreting a completed detector record.

INV-COMPLETE-001 · matrix completion, mask graph, incoherence, missing detector rows

Prerequisites · [INV-FACTORS-001](INV-FACTORS-001.md)

Evidence · source_checked, derivation_checked

## [Uniqueness on a union of cosparse waveform spaces](INV-COSUPPORT-001.md)

Compare the measurement kernel with sums of candidate subspaces before claiming that sparse analysis coefficients identify a waveform.

INV-COSUPPORT-001 · analysis sparsity, cosupport, union of subspaces, secant injectivity

Prerequisites · [INV-SPARSE-001](INV-SPARSE-001.md)

Evidence · source_checked, derivation_checked

## [Can low-rank and sparse components be separated in a detector array?](INV-FACTORS-001.md)

Use support, factor ambiguities and tensor uniqueness conditions to assess which components of a time-frequency array can be assigned a physical origin.

INV-FACTORS-001 · matrix factorization, low-rank models, robust principal component analysis, principal component pursuit, tensor factorization, CP decomposition, Tucker decomposition

Prerequisites · [NET-RANK-001](NET-RANK-001.md)

Failure cases · [FAIL-INV-001](FAIL-INV-001.md)

Evidence · source_checked, derivation_checked

## [Gradient cosparsity, connected regions and invisible offsets](INV-GRADIENT-001.md)

Derive the dimension of a piecewise-constant image model from a graph of zero differences and check which offsets the network measures.

INV-GRADIENT-001 · graph total variation, fused lasso, gradient cosparsity, piecewise-constant fields

Prerequisites · [INV-COSUPPORT-001](INV-COSUPPORT-001.md)

Evidence · source_checked, derivation_checked

## [Dual certificates for exact nuclear-norm completion](INV-NUCLEAR-CERT-001.md)

Distinguish sufficient optimality conditions for recovering a particular low-rank matrix from assumptions on the random sampling ensemble.

INV-NUCLEAR-CERT-001 · nuclear norm completion, dual certificate, tangent space, subgradient

Prerequisites · [INV-COMPLETE-001](INV-COMPLETE-001.md)

Evidence · source_checked, derivation_checked

## [Which waveform components does a regularized network fit measure?](INV-REG-001.md)

Resolve regularized estimates into data-constrained and prior-constrained modes, and propagate each kind of uncertainty.

INV-REG-001 · linear inverse problem, nonlinear inverse problem, Tikhonov, Gaussian prior, variational regularization, resolution matrix, identifiability

Prerequisites · [NET-RECON-001](NET-RECON-001.md)

Failure cases · [FAIL-CLEAN-GUIDE-001](FAIL-CLEAN-GUIDE-001.md)

Evidence · source_checked, derivation_checked

## [When can sparse coefficients identify a coherent waveform?](INV-SPARSE-001.md)

Check identifiability of the projected dictionary, choose a noise radius or penalty, and separate waveform denoising from search significance.

INV-SPARSE-001 · sparse representations, compressed sensing, dictionary learning, basis pursuit denoising, LASSO, proximal gradient, soft thresholding, convex optimization

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-INV-001](FAIL-INV-001.md)

Evidence · source_checked, derivation_checked

## [Dense perturbations in principal component pursuit](INV-STABLE-PCP-001.md)

Separate assumptions on rank incoherence, sparse support and dense noise radius when applying a matrix decomposition to detector transients.

INV-STABLE-PCP-001 · stable principal component pursuit, noisy robust PCA, structured corruption, dense perturbations

Prerequisites · [INV-FACTORS-001](INV-FACTORS-001.md)

Evidence · source_checked, derivation_checked

## [Angles between response subspaces and worst-case signal loss](RMT-ANGLES-001.md)

Singular values of a cross-basis Gram matrix determine best and worst retained coherent power across all polarizations.

RMT-ANGLES-001 · principal angles, canonical correlations, chordal distance, worst-case polarization mismatch

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-CCA-SATURATION-001](FAIL-CCA-SATURATION-001.md)

Evidence · source_checked, derivation_checked

## [Finite-sample operator error for bounded covariance contributions](RMT-BERNSTEIN-001.md)

Convert independent bounded outer-product errors into a probability bound for all filter directions simultaneously.

RMT-BERNSTEIN-001 · matrix Bernstein, operator concentration, finite covariance sample

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md)

Evidence · source_checked, derivation_checked

## [Null canonical correlation, nuisance regression and geometric saturation](RMT-CCA-NULL-001.md)

Map the largest fitted cross-correlation to two independent projected Gaussian scatters with the correct residual degrees of freedom.

RMT-CCA-NULL-001 · canonical correlation analysis, canonical roots, spurious coherence

Prerequisites · [RMT-JACOBI-ROOT-001](RMT-JACOBI-ROOT-001.md), [RMT-ANGLES-001](RMT-ANGLES-001.md)

Failure cases · [FAIL-CCA-SATURATION-001](FAIL-CCA-SATURATION-001.md)

Evidence · source_checked, derivation_checked

## [Random sensor coverage and matrix Chernoff bounds](RMT-CHERNOFF-001.md)

Check whether bounded independent information contributions cover every direction before estimating a network parameter.

RMT-CHERNOFF-001 · matrix Chernoff, random information matrix, lower tail, experimental design

Prerequisites · [RMT-BERNSTEIN-001](RMT-BERNSTEIN-001.md)

Evidence · source_checked, derivation_checked

## [Concentration of a rectangular cross-channel response](RMT-DILATION-001.md)

Use self-adjoint dilation to keep the input-side and output-side variance contributions when bounding a non-square operator.

RMT-DILATION-001 · Hermitian dilation, rectangular matrix Bernstein, cross covariance concentration

Prerequisites · [RMT-BERNSTEIN-001](RMT-BERNSTEIN-001.md)

Evidence · source_checked, derivation_checked

## [Population eigengaps and perturbation of a measured noise subspace](RMT-GAP-001.md)

Control eigenspace rotation by the covariance perturbation divided by the outside gap of a specified spectral cluster.

RMT-GAP-001 · Davis–Kahan, eigenspace perturbation, population eigengap, degenerate covariance modes

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md)

Failure cases · [FAIL-GRAM-ENDPOINT-001](FAIL-GRAM-ENDPOINT-001.md)

Evidence · source_checked, derivation_checked

## [The zero singular directions in a response-perturbation bound](RMT-GRAM-GAP-001.md)

Use the full Gram spectrum when propagating calibration error into weak right or left singular subspaces.

RMT-GRAM-GAP-001 · singular-vector perturbation, Wedin, Gram spectrum, rank-deficient boundary

Prerequisites · [RMT-GAP-001](RMT-GAP-001.md)

Failure cases · [FAIL-GRAM-ENDPOINT-001](FAIL-GRAM-ENDPOINT-001.md)

Evidence · source_checked, derivation_checked

## [A two-scatter greatest-root test with common unknown covariance](RMT-JACOBI-ROOT-001.md)

Identify a scale-free extremal test for a covariance departure over all fitted directions.

RMT-JACOBI-ROOT-001 · Jacobi ensemble, double Wishart, greatest root

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Failure cases · [FAIL-CCA-SATURATION-001](FAIL-CCA-SATURATION-001.md)

Evidence · source_checked, derivation_checked

## [A finite template bank under a random metric embedding](RMT-JL-BANK-001.md)

Bound simultaneous pairwise template distortion and distinguish this event from calibration over noise draws.

RMT-JL-BANK-001 · Johnson–Lindenstrauss, sparse random projection, finite bank embedding

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md)

Evidence · source_checked, derivation_checked

## [Covariance from independent paired differences with unknown mean](RMT-PAIR-COV-001.md)

Eliminate an unknown common mean without giving a matrix concentration theorem dependent centered summands.

RMT-PAIR-COV-001 · paired difference covariance, unknown mean covariance, heavy-tailed features

Prerequisites · [RMT-SPECTRAL-ROBUST-001](RMT-SPECTRAL-ROBUST-001.md)

Evidence · source_checked, derivation_checked

## [An independent residual certificate for an approximate basis](RMT-PROBE-001.md)

Use out-of-sketch probes to certify matrix approximation and distinguish that probability from a scientific false-alarm probability.

RMT-PROBE-001 · a posteriori residual, Gaussian test vectors, operator norm certificate, adaptive range finding

Prerequisites · [RMT-RANGE-001](RMT-RANGE-001.md)

Failure cases · [FAIL-SKETCH-PROBE-001](FAIL-SKETCH-PROBE-001.md)

Evidence · source_checked, derivation_checked

## [Randomized range approximation and loss of coherent signal](RMT-RANGE-001.md)

Translate a matrix approximation error into lost signal energy for a specified family of input amplitudes.

RMT-RANGE-001 · randomized SVD, range finder, Gaussian sketch, oversampling, subspace iteration

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md)

Failure cases · [FAIL-SKETCH-PROBE-001](FAIL-SKETCH-PROBE-001.md)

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

## [Exact Gaussian detection information after a linear sketch](RMT-SKETCH-POWER-001.md)

Compute the noncentrality surviving a fixed sketch, including the induced covariance, and expose when template distance preservation is insufficient.

RMT-SKETCH-POWER-001 · sketched detection power, projection sufficiency, row space information

Prerequisites · [RMT-JL-BANK-001](RMT-JL-BANK-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked

## [Testing for a sparse covariance spike](RMT-SPARSE-PCA-001.md)

A sparse variance direction can be detectable below the dense spectral edge when the support search is charged to the null.

RMT-SPARSE-PCA-001 · sparse PCA detection, sparse largest eigenvalue, spiked covariance testing, restricted Rayleigh quotient

Prerequisites · [RMT-SPIKE-001](RMT-SPIKE-001.md)

Evidence · source_checked, derivation_checked

## [A convex upper bound for sparse eigenvalue detection](RMT-SPARSE-SDP-001.md)

Lift a sparse direction into a positive semidefinite matrix and determine which detection thresholds survive the relaxation.

RMT-SPARSE-SDP-001 · semidefinite relaxation, sparse PCA optimization, entrywise matrix norm

Prerequisites · [RMT-SPARSE-PCA-001](RMT-SPARSE-PCA-001.md)

Evidence · source_checked, derivation_checked

## [Robust matrix means by spectral truncation](RMT-SPECTRAL-ROBUST-001.md)

Estimate a Hermitian mean under finite second matrix moment and identify the fourth-moment cost for covariance estimation.

RMT-SPECTRAL-ROBUST-001 · spectral truncation, matrix Catoni estimator, heavy-tailed covariance, matrix mean

Prerequisites · [RMT-BERNSTEIN-001](RMT-BERNSTEIN-001.md)

Evidence · source_checked, derivation_checked

## [What does an outlying sample covariance eigenvalue identify?](RMT-SPIKE-001.md)

Use the aspect ratio and eigenvector overlap to distinguish a high-dimensional spectral outlier from an accurately recovered noise direction.

RMT-SPIKE-001 · Marchenko–Pastur law, random matrix theory, sample covariance eigenvalues, spiked covariance, BBP transition, covariance shrinkage

Prerequisites · [PROB-ADAPT-001](PROB-ADAPT-001.md)

Evidence · source_checked, derivation_checked

## [Lower covariance edge and inverse instability](RMT-WISHART-LOWER-001.md)

Use the lower soft edge to diagnose inverse amplification in a rectangular, real white training model.

RMT-WISHART-LOWER-001 · smallest eigenvalue, hard edge, reflected Tracy–Widom

Prerequisites · [RMT-WISHART-UPPER-001](RMT-WISHART-UPPER-001.md)

Evidence · source_checked, derivation_checked

## [Upper soft edge of a real white sample covariance](RMT-WISHART-UPPER-001.md)

Translate a Tracy–Widom quantile for a real white Wishart scatter into the units of a covariance eigenvalue.

RMT-WISHART-UPPER-001 · Tracy–Widom F1, upper soft edge, largest latent root

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Evidence · source_checked, derivation_checked

## [Detecting a signal subspace in deterministic interference](STAT-SUBSPACE-001.md)

Profile the same nuisance mean under both hypotheses, count the remaining signal directions, and calibrate the statistic for a known noise level or a fitted scalar variance.

STAT-SUBSPACE-001 · matched subspace detector, interference rejection, nested linear models, partial F-test

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-SUBSPACE-001](FAIL-SUBSPACE-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Directional multiscale analysis of extended image structures](TF-CURVELET-001.md)

Relate curvelet aspect ratio to local edge curvature and identify the assumptions needed to apply directional filtering to a strain spectrogram.

TF-CURVELET-001 · curvelet transform, parabolic scaling, directional frame, extended structure detection, edge sparsity

Prerequisites · [TF-ATOMS-001](TF-ATOMS-001.md)

Evidence · source_checked, derivation_checked
