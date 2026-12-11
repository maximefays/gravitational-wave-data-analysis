# detector-response

## [Finite light-travel-time antenna response](DET-ARM-001.md)

Construct the direction-dependent complex response when a wave changes during the photon's round trip.

DET-ARM-001 · finite-arm transfer function, long-wavelength approximation, Michelson response

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked

## [Arm-cavity storage, poles and free spectral range](DET-CAVITY-001.md)

Separate optical storage and direction-dependent antenna factors when reasoning about high-frequency response.

DET-CAVITY-001 · Fabry–Perot arm cavity, storage time, cavity pole, free spectral range

Prerequisites · [DET-ARM-001](DET-ARM-001.md)

Evidence · source_checked, derivation_checked

## [Timing bias from frequency-dependent calibration phase](DET-PHASEBIAS-001.md)

Project a small phase error onto the arrival-time and constant-phase directions with the waveform-specific spectral weights.

DET-PHASEBIAS-001 · calibration systematics, phase slope, clock error

Prerequisites · [NET-TIMING-001](NET-TIMING-001.md), [DET-READOUT-001](DET-READOUT-001.md)

Evidence · source_checked, derivation_checked

## [Reconstructing strain from a controlled interferometer](DET-READOUT-001.md)

Restore the displacement removed by differential-arm feedback and propagate amplitude and timing errors into calibrated strain.

DET-READOUT-001 · DARM, external differential arm length, DC readout, response calibration, photon calibrator

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Delay and tensor response of a short burst](DET-RESP-001.md)

Map geocentric polarization coefficients into site strain with a consistent delay sign and covariance frame.

DET-RESP-001 · antenna factor, arrival-time phase, plane wave

Evidence · source_checked, derivation_checked
