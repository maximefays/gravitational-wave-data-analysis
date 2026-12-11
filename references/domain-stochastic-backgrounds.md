# stochastic-backgrounds

## [Which anisotropic sky powers can a detector network resolve?](SGWB-MAP-001.md)

Estimate angular power from detector cross spectra, propagate its sampling covariance through regularization, and test which sky components are confounded by environmental correlations.

SGWB-MAP-001 · stochastic sky map, dirty map, Fisher matrix, anisotropic cross-correlation, sky resolution operator

Prerequisites · [SGWB-ORF-001](SGWB-ORF-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Gaussian waveform marginalization as an additive signal covariance](SGWB-MARG-001.md)

Integrating latent Gaussian strain shifts the network covariance by the response-projected signal covariance and retains a determinant penalty.

SGWB-MARG-001 · random effects, stochastic templates, covariance likelihood, Gaussian convolution, Woodbury identity

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md)

Failure cases · [FAIL-NULLCOV-001](FAIL-NULLCOV-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Overlap reduction as a response-weighted angular covariance](SGWB-ORF-001.md)

Construct a Hermitian signal cross spectrum by propagating independent sky-polarization modes through detector responses with the correct phase and sky normalization.

SGWB-ORF-001 · overlap reduction function, isotropic stochastic background, anisotropic covariance kernel, directional overlap

Prerequisites · [SGWB-MARG-001](SGWB-MARG-001.md), [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Cross power with uncertain independent detector variances](SGWB-SCORE-001.md)

Separate covariance-likelihood terms, derive the local cross-power score after accounting for unknown auto-noise, and identify an exact instrumental common-mode degeneracy.

SGWB-SCORE-001 · stochastic cross-correlation, efficient score, covariance confounding, common-mode instrumental noise

Prerequisites · [SGWB-MARG-001](SGWB-MARG-001.md)

Evidence · source_checked, derivation_checked, numerical_tested
