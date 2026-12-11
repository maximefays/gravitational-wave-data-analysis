# compact-binaries

## [Frequency-band residual test for a matched-filter trigger](CBC-BANDCHI-001.md)

Derive Allen's consistency statistic and its real or complex degrees of freedom for a predetermined waveform and independent Gaussian frequency bands.

CBC-BANDCHI-001 · Allen chi-squared, frequency-bin veto, signal consistency

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked

## [Inspiral energy balance and the observable chirp mass](CBC-CHIRP-001.md)

Infer the leading mass combination and time-frequency residence from a circular radiation-driven inspiral.

CBC-CHIRP-001 · chirp mass, frequency evolution, quadrupole balance

Prerequisites · [PHY-QUAD-001](PHY-QUAD-001.md)

Failure cases · [FAIL-CHIRPMASS-001](FAIL-CHIRPMASS-001.md)

Evidence · source_checked, derivation_checked

## [Template covering, sensitivity loss and population weighting](CBC-COVER-001.md)

Translate an amplitude-match requirement into local template density and then into a population-dependent loss of detectable volume.

CBC-COVER-001 · template placement, covering radius, bank density

Prerequisites · [CBC-METRIC-001](CBC-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Foreground–background point-process rates from ranked candidates](CBC-MARKRATE-001.md)

Convert a distribution of selected candidate scores into signal and background count inference while retaining the distinction between event odds and a noise tail.

CBC-MARKRATE-001 · astrophysical probability, marked Poisson mixture, foreground count

Prerequisites · [CBC-SUBSETRANK-001](CBC-SUBSETRANK-001.md), [BAYES-SELECT-001](BAYES-SELECT-001.md)

Evidence · source_checked, derivation_checked

## [Template mismatch as a projected metric](CBC-METRIC-001.md)

Construct the local template-bank distance after removing extrinsic time and phase and distinguish mismatch from parameter covariance.

CBC-METRIC-001 · template-bank metric, ambiguity function, minimal match

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md), [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [Standard sirens, detector-frame mass and inclination degeneracy](CBC-SIREN-001.md)

Recover the distance scale of a compact binary and identify where waveform data leave source redshift and orientation confounded.

CBC-SIREN-001 · standard siren, redshifted mass, distance-inclination degeneracy

Prerequisites · [CBC-CHIRP-001](CBC-CHIRP-001.md), [DET-RESP-001](DET-RESP-001.md)

Failure cases · [FAIL-CHIRPMASS-001](FAIL-CHIRPMASS-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood ranking with detector participation and censored SNRs](CBC-SUBSETRANK-001.md)

Use the identities of operating and triggered instruments as part of a candidate's mark while integrating over shared source geometry.

CBC-SUBSETRANK-001 · GstLAL likelihood ratio, detector subset, censored network triggers

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md), [CBC-BANDCHI-001](CBC-BANDCHI-001.md)

Evidence · source_checked, derivation_checked

## [Noncentral consistency statistics for mismatched signals](CBC-VETOPOWER-001.md)

Bound the expected frequency-residual power when a real signal misses a matched-filter template, including loud-signal veto failures.

CBC-VETOPOWER-001 · mismatch noncentrality, signal consistency bias, glitch rejection

Prerequisites · [CBC-BANDCHI-001](CBC-BANDCHI-001.md), [CBC-METRIC-001](CBC-METRIC-001.md)

Evidence · source_checked, derivation_checked
