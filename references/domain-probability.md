# probability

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
