# Random matrices and high-dimensional statistics

Which matrix dimension grows, what is the sampling regime and which eigenvectors are estimable?

[Covariance spectra and detection power](syntheses-covariance-spectra-and-detection.md)

[Detector geometry and null constraints](route-network-analysis.md)

## [Predictive likelihood with covariance learned from finite secondary data](BAYES-COVPRED-001.md)

Integrate a common uncertain covariance for one real primary, identify the resulting t scale and distinguish predictive conditioning from a fixed-covariance null law.

BAYES-COVPRED-001 · inverse Wishart predictive, Sellentin–Heavens likelihood, multivariate Student, training covariance uncertainty

Prerequisites · [PROB-WISHART-PRECISION-001](PROB-WISHART-PRECISION-001.md)

Evidence · source_checked, derivation_checked

## [Can low-rank and sparse components be separated in a detector array?](INV-FACTORS-001.md)

Use support, factor ambiguities and tensor uniqueness conditions to assess which components of a time-frequency array can be assigned a physical origin.

INV-FACTORS-001 · matrix factorization, low-rank models, robust principal component analysis, principal component pursuit, tensor factorization, CP decomposition, Tucker decomposition

Prerequisites · [NET-RANK-001](NET-RANK-001.md)

Failure cases · [FAIL-INV-001](FAIL-INV-001.md)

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
