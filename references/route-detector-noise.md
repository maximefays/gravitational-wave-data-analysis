# Detector noise and subtraction

Which disturbance is observable to the witnesses and can signal enter the subtraction?

[Causal sensor placement and residual bounds](syntheses-array-design-and-delayed-gravity-prediction.md)

## [Reconstructing strain from a controlled interferometer](DET-READOUT-001.md)

Restore the displacement removed by differential-arm feedback and propagate amplitude and timing errors into calibrated strain.

DET-READOUT-001 · DARM, external differential arm length, DC readout, response calibration, photon calibrator

Prerequisites · [DET-RESP-001](DET-RESP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Folded discrete periodogram and Fourier noise covariance](DSP-PSD-001.md)

Convert a real finite record into a one-sided density per hertz, integrate it consistently, and synthesize coloured Gaussian strain with that target density.

DSP-PSD-001 · periodogram, one-sided PSD, rFFT bin folding, spectral density, noise synthesis, Parseval, Welch averaging

Failure cases · [FAIL-DSP-001](FAIL-DSP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested, real_data_tested

## [Unit-variance whitening on a real discrete Fourier grid](DSP-WHITEN-001.md)

Derive the multiplier that maps a known one-sided folded PSD to identity time-domain covariance and distinguish it from unit-complex-variance spectral whitening.

DSP-WHITEN-001 · whitening, one-sided ASD, unit variance, inverse spectral factor, coloured noise

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-DSP-001](FAIL-DSP-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Propagating seismic cross spectra to an Einstein Telescope background estimate](ET-SEISMIC-001.md)

Convert a measured displacement cross spectrum to a strain bias with the transfer functions, phase and baseline normalization of the proposed detector.

ET-SEISMIC-001 · correlated Newtonian noise, ET seismic budget, body waves, displacement cross spectrum

Prerequisites · [SGWB-ORF-001](SGWB-ORF-001.md), [SGWB-SCORE-001](SGWB-SCORE-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Coherent environmental sensing with correlated witness errors](NOISE-ARRAY-001.md)

Compute how much an additional sensor improves field measurement given its gain, self-noise and common environmental contamination.

NOISE-ARRAY-001 · sensor fusion, magnetometers, generalized least squares

Prerequisites · [NOISE-WITNESS-001](NOISE-WITNESS-001.md)

Evidence · source_checked, derivation_checked

## [Newtonian acceleration from compressional and shear displacement](NOISE-BODY-001.md)

Predict the gravitational acceleration of an underground test mass from a mixture of seismic modes and expose a zero-correlation geometry.

NOISE-BODY-001 · body waves, Newtonian noise, cavity wall, compressional and shear mixture

Prerequisites · [NOISE-WIENER-001](NOISE-WIENER-001.md)

Evidence · source_checked, derivation_checked

## [The irreducible latency penalty in causal Wiener subtraction](NOISE-CAUSAL-001.md)

Compute the residual increment caused by withholding future witness samples, even for an indefinitely long filter.

NOISE-CAUSAL-001 · causal Wiener filter, spectral factorization, innovations, lookahead

Prerequisites · [NOISE-WIENER-001](NOISE-WIENER-001.md)

Failure cases · [FAIL-CAUSAL-WITNESS-001](FAIL-CAUSAL-WITNESS-001.md)

Evidence · source_checked, derivation_checked

## [Discrete sensor design and a computable confidence-volume bound](NOISE-DOPT-001.md)

Bound what any array of a fixed size can measure under a specified linear parametric field model.

NOISE-DOPT-001 · D-optimal design, log determinant, convex relaxation, sensor thinning

Prerequisites · [PE-FISHER-001](PE-FISHER-001.md)

Evidence · source_checked, derivation_checked

## [The spatial prior and its native interpolation space](NOISE-GPSUPPORT-001.md)

Determine whether a deterministic smoothness guarantee covers a typical draw from the Gaussian field used to design the sensors.

NOISE-GPSUPPORT-001 · Karhunen–Loève expansion, Gaussian process sample paths, model support, Cameron-Martin space

Prerequisites · [NOISE-POWERFUNCTION-001](NOISE-POWERFUNCTION-001.md)

Evidence · source_checked, derivation_checked

## [When a kernel ridge penalty is a witness noise variance](NOISE-KERNELRIDGE-001.md)

Match averaging convention and kernel scale before giving a regularization parameter a physical interpretation.

NOISE-KERNELRIDGE-001 · kernel ridge regression, heteroscedastic sensors, nugget, regularization units

Prerequisites · [NOISE-KRIGFUNCTION-001](NOISE-KRIGFUNCTION-001.md)

Evidence · source_checked, derivation_checked

## [Spatial prediction of a gravity functional from point witnesses](NOISE-KRIGFUNCTION-001.md)

Propagate a spatial covariance through the actual Newtonian target and sensor operators before interpreting a posterior residual.

NOISE-KRIGFUNCTION-001 · Gaussian process regression, kriging, linear functionals, gravity gradients

Prerequisites · [NOISE-WIENER-001](NOISE-WIENER-001.md)

Evidence · source_checked, derivation_checked

## [Conditional value of an additional witness sensor](NOISE-MARGINALSENSOR-001.md)

Quantify incremental cancellation from a candidate witness after the existing array has already accounted for shared field information.

NOISE-MARGINALSENSOR-001 · sensor placement, partial coherence, conditional residual variance

Prerequisites · [NOISE-PSARRAY-001](NOISE-PSARRAY-001.md)

Evidence · source_checked, derivation_checked

## [Regressing a witnessed modulation and testing signal transfer](NOISE-MOD-001.md)

Form products of a fast carrier and slow witnesses, freeze their filters, and measure residual noise and injected signal transfer separately.

NOISE-MOD-001 · NonSENS, sideband subtraction, bilinear coupling, witness safety

Prerequisites · [NOISE-WIENER-001](NOISE-WIENER-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Normalized online adaptation and candidate self-fitting](NOISE-NLMS-001.md)

Determine exactly how much an instantaneous normalized update reduces the residual on the sample that drove it.

NOISE-NLMS-001 · normalized LMS, innovation, instantaneous leverage, adaptation leakage

Prerequisites · [NOISE-RLS-001](NOISE-RLS-001.md)

Evidence · source_checked, derivation_checked

## [A deterministic interpolation-error certificate for a sparse sensor array](NOISE-POWERFUNCTION-001.md)

Translate a noiseless GP interpolation variance into a sharp worst-case error on a declared function class.

NOISE-POWERFUNCTION-001 · RKHS power function, optimal recovery, kriging variance, worst-case error

Prerequisites · [NOISE-KRIGFUNCTION-001](NOISE-KRIGFUNCTION-001.md)

Evidence · source_checked, derivation_checked

## [Preview time, spatial propagation and sensor placement](NOISE-PREVIEW-001.md)

Determine whether a physically upstream sensor increases useful warning time for the field one intends to cancel.

NOISE-PREVIEW-001 · preview sensing, propagation delays, causality, spatial diversity

Prerequisites · [NOISE-CAUSAL-001](NOISE-CAUSAL-001.md)

Failure cases · [FAIL-CAUSAL-WITNESS-001](FAIL-CAUSAL-WITNESS-001.md)

Evidence · source_checked, derivation_checked

## [Spatial covariance of longitudinal and transverse body-wave fields](NOISE-PSARRAY-001.md)

Construct directional witness covariances from isotropic plane waves and use them to diagnose sensor-placement observability.

NOISE-PSARRAY-001 · P-wave steering, S-wave covariance, seismic array design

Prerequisites · [NOISE-BODY-001](NOISE-BODY-001.md), [NOISE-WIENER-001](NOISE-WIENER-001.md)

Evidence · source_checked, derivation_checked

## [Sensor self-noise and the information in colocated replicas](NOISE-REPLICATE-001.md)

Separate a common environmental component from independent readout noise and quantify the limit set by common sensor noise.

NOISE-REPLICATE-001 · replicate witnesses, common-mode self-noise, errors in variables, instrument floor

Prerequisites · [NOISE-WITNESS-001](NOISE-WITNESS-001.md)

Evidence · source_checked, derivation_checked

## [Recursive least squares in a drifting witness model](NOISE-RLS-001.md)

Derive the memory and information matrix of an online transfer fit, and diagnose the effect of repeatedly using the current regressor in place of its history.

NOISE-RLS-001 · RLS, forgetting factor, adaptive filtering, nonstationary coupling

Prerequisites · [NOISE-CAUSAL-001](NOISE-CAUSAL-001.md)

Evidence · source_checked, derivation_checked

## [Array design across uncertain propagation models](NOISE-ROBUSTDESIGN-001.md)

Specify the field models covered by an array-design guarantee and identify designs that cannot distinguish even one of them.

NOISE-ROBUSTDESIGN-001 · robust design, worst-case placement, propagation uncertainty

Prerequisites · [NOISE-DOPT-001](NOISE-DOPT-001.md)

Evidence · source_checked, derivation_checked

## [Designing sensor precision for one physical functional](NOISE-TARGETDESIGN-001.md)

Identify when a chosen array can estimate gravitational acceleration despite an unidentified nuisance field.

NOISE-TARGETDESIGN-001 · c-optimal design, estimability, goal-oriented sensor placement, Schur complement design

Prerequisites · [NOISE-DOPT-001](NOISE-DOPT-001.md)

Evidence · source_checked, derivation_checked

## [Predicting residual Newtonian noise from witness geometry](NOISE-WIENER-001.md)

Compute a witness array's residual target power from the witness and target cross spectra, sensor self-noise and the direction being measured.

NOISE-WIENER-001 · Wiener subtraction, seismic sensor array, Rayleigh waves, multiple coherence

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-CAUSAL-WITNESS-001](FAIL-CAUSAL-WITNESS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Witness self-noise and the residual correlated strain spectrum](NOISE-WITNESS-001.md)

Distinguish the regression coefficient optimal for single-site subtraction from the physical coupling and the cross-site residual bias.

NOISE-WITNESS-001 · Schumann noise, witness SNR, errors in variables

Prerequisites · [NOISE-WIENER-001](NOISE-WIENER-001.md)

Evidence · source_checked, derivation_checked
