---
id: GLOSSARY
title: Gravitational-wave analysis terminology and reporting usage
sources: [PAPER-DAVIS-DETCHAR, PAPER-LVC-2020, PAPER-COVAS-2018, PAPER-LVK-LONG-O4A, PAPER-SUTTON-2010, PAPER-WAS-2010, PAPER-GWTC2-O3A, PAPER-SUTTON-2013, PAPER-BIWER-HARDWARE, PAPER-ESSICK-O4-INJECTIONS, PAPER-SCHAFER-MLGWSC1, PAPER-MISHRA-2021, PAPER-THRANE-TALBOT-2019, PAPER-DRIGGERS-O2, PAPER-VAJENTE-2020, PAPER-KOLEY-ADAPTIVE, PAPER-BADARACCO-2019, PAPER-LVK-CW-O3, PAPER-LVK-ISOTROPIC-O3, PAPER-LVC-GRB-O2, PAPER-REGIMBAU-ET-MDC]
concepts: [DSP-PSD-001, BURST-SLIDES-001, STAT-TRIALS-001, PHY-HRSS-001, BURST-RANGE-001, BURST-TRIGGERROC-001, ML-SEGMENT-001, NOISE-WIENER-001, CW-FSTAT-001, SGWB-ORF-001, ET-NULLPSD-001]
---
# Gravitational-wave analysis terminology and reporting usage

Look up a term, symbol or acronym in the first column. Each group gives the source edition and locators for its definitions and examples. A pipeline name next to a statistic identifies the implementation whose meaning travels with that statistic.

## Observing time, strain and instrument state

Davis et al. describe these terms for LIGO O2/O3. The guide defines strain and transient conditioning. Covas et al. document line and comb investigations in O1/O2. [PAPER-DAVIS-DETCHAR, §§3.1–3.2, 4.1–4.2, 5.2–5.5](https://arxiv.org/pdf/2101.11673v3) · [PAPER-LVC-2020, §§2–6, 9.3](https://arxiv.org/pdf/1908.11170v3) · [PAPER-COVAS-2018, §§III–VI](https://arxiv.org/pdf/1801.07204v1)

| Term and aliases | Definition and reporting usage |
|---|---|
| Observing run (O1, O2, O3, O4) | Scheduled campaign of operations. Subruns such as O3a denote epochs within a run. Identify the participating detectors and the time actually searched. |
| Observing mode, science mode | Instrument state in which operators intend the calibrated detector output to be used for science. Passing an observing-state flag precedes additional analysis-specific cuts. |
| Segment, segment list | A contiguous time interval satisfying a stated condition, or a list of such intervals. Give GPS boundaries and endpoint convention. “Segment” can also mean an FFT or analysis block of fixed duration. |
| Duty factor, duty cycle | Fraction of a declared reference interval spent in a specified operating condition. Specify the detector or network and whether analysis-quality cuts have already been applied. |
| Coincident livetime, analyzed foreground time | Duration for which the required detectors jointly furnish usable data after the specified cuts. Account for gaps, padding and configuration changes before using it as a probability or rate denominator. |
| Strain, calibrated strain, $h(t)$ | Dimensionless differential length response expressed as fractional change in arm length. Record sample rate, calibration version, valid band and whether the product includes offline noise subtraction. |
| Calibration uncertainty | Uncertainty in the conversion from instrument readout to physical strain amplitude and phase as a function of frequency and epoch. Phase and timing affect coherent inference even when amplitude errors are small. |
| Data-quality flag, DQ flag | Time-dependent metadata about detector state or known artifacts. A flag can denote good time or bad time. Quote the release, active-state polarity and analysis category. |
| Veto, data-quality veto | Rule rejecting time or candidates with specified evidence of contamination. An instrument veto based on safe auxiliary channels differs from a signal-consistency test based on strain. |
| Deadtime | Time removed by the veto divided by the analyzable time before the veto, or the removed duration when given in seconds. Use the union of overlapping veto intervals. |
| Veto efficiency | Fraction of a declared trigger or glitch sample removed by the veto. Report trigger threshold and coincidence window. Detection efficiency instead counts recovered signal injections. |
| Auxiliary channel, safe channel | An auxiliary channel monitors the instrument or environment. Suitability for an automatic veto requires evidence that a GW-like excitation does not drive it enough to cause false rejection. |
| Glitch, transient instrumental noise | A short-lived disturbance in strain or another channel. Its duration and morphology depend on the transform and the physical disturbance. A morphological label alone does not establish a coupling path. |
| Omicron, omega scan, Gravity Spy | Omicron generates triggers from excess energy on a multi-Q tiling. An omega scan visualizes localized time–frequency energy. Gravity Spy classifies glitch morphologies using images. Distinguish the generated trigger, its visualization and its class label. |
| Gating, inverse taper | Multiplying strain by a time window that smoothly suppresses a short disturbance and limits downstream filter ringing. Report gate boundaries, nearby signal loss and impact on the PSD estimate. |
| Spectral line, comb, notch | A line is narrowband excess power. A comb is a family of approximately regularly spaced lines. A notch excludes or attenuates a specified frequency interval and can also remove signal power. |

## Spectra, bursts and network reconstruction

The O4a paper describes the event construction and ranking specific to cWB and PySTAMPAS. X-Pipeline distinguishes coherent and incoherent energies. [PAPER-LVC-2020, §§4–5, Figs. 3–9](https://arxiv.org/pdf/1908.11170v3) · [PAPER-LVK-LONG-O4A, §III A–B](https://arxiv.org/pdf/2507.12282v2) · [PAPER-SUTTON-2010, §§II–III](https://arxiv.org/pdf/0908.3665v2)

| Term and aliases | Definition and reporting usage |
|---|---|
| Power spectral density, PSD, $S_h(f)$ | Strain power per unit frequency, in strain²/Hz. State one- or two-sided convention, window, averaging and epoch. A periodogram estimates a spectrum from a finite record. |
| Amplitude spectral density, ASD | Square root of a PSD, in strain/√Hz. An ASD plot characterizes noise versus frequency. A transient’s $h_{\rm rss}$ has the same units but a different definition and measurement. |
| Cross-spectral density, CSD, cross spectrum | Complex cross-power per unit frequency between two time series. Give conjugation order, windows and averaging. Its phase carries relative delay information. |
| Magnitude-squared coherence, MSC | Squared magnitude of the averaged cross spectrum divided by the product of the averaged auto spectra. Computed on a single nonzero Fourier pair it is always one. It describes linear association, which may arise from signal or noise. |
| Whitening | Frequency-dependent rescaling by inverse noise ASD, with a stated transform normalization. This flattens the expected noise spectrum under the assumed PSD. Whitened samples can retain glitches and correlations. |
| Window, taper, spectral leakage | A taper smooths finite-record boundaries to control redistribution of power across Fourier bins. Window shape and overlap affect resolution, normalization and covariance between estimates. |
| Short-time Fourier transform, STFT, spectrogram | Windowed Fourier coefficients on successive time blocks. A spectrogram normally displays squared magnitudes or normalized powers. For an unpadded duration $T$, native bin spacing is $1/T$; display interpolation adds no physical resolution. |
| Time–frequency tile, TF pixel | Localized coefficient or cell with time, frequency, duration and bandwidth. Its statistic can be single-site energy or a network quantity. Give the transform and pixel normalization. |
| Cluster, track, trigger | A cluster groups selected tiles under a connectivity rule. A track follows a time–frequency trajectory. A trigger is a pipeline output after a defined selection stage. Several tiles or triggers may represent one event. |
| Excess power, unmodelled burst | Excess power is energy above the estimated noise floor in a selected subspace or region. An unmodelled burst search admits a broad family of waveforms while still imposing bandwidth, duration and coherence assumptions. |
| Coherent WaveBurst, cWB | Network burst search that reconstructs coherent excess power using detector responses. Specify search generation, category, transformations and final event rank. Different cWB configurations can have different calibrated backgrounds. |
| STAMP, PySTAMPAS | STAMP denotes the Stochastic Transient Analysis Multi-detector Pipeline. PySTAMPAS is a hierarchical all-sky long-transient pipeline that constructs single-detector clusters and tests network consistency. Cite the particular implementation and map construction. |
| Coincidence, coherence | Coincidence tests consistency of triggers, often in time and template. A coherent analysis constrains relative timing, amplitudes or phases through a common source response. Cross-detector coincidence alone leaves accidental triggers. |
| Coherent energy, null energy, null stream | Coherent energy measures power compatible with a network signal model. A null stream is a linear combination canceling its modeled response, and null energy is a measure of residual power there. State the assumed sky, polarizations and noise weighting. |
| Ranking statistic, detection statistic | Scalar used to order candidate events in the specified search. The ranking statistic can combine SNR, coherence, glitch rejection and classifier outputs. A numeric rank acquires significance through its noise distribution. |

## Background, thresholds and candidates

The rate construction depends on event formation and trials. The triggered-search percentile example uses a distribution of loudest events in equal-duration windows. [PAPER-WAS-2010, §§II–IV](https://arxiv.org/pdf/0906.2120v2) · [PAPER-SUTTON-2010, §III E, Fig. 8](https://arxiv.org/pdf/0908.3665v2) · [PAPER-LVK-LONG-O4A, §§III–V, Figs. 1–3](https://arxiv.org/pdf/2507.12282v2) · [PAPER-GWTC2-O3A, §IV, Table IV](https://arxiv.org/pdf/2010.14527v3)

| Term and aliases | Definition and reporting usage |
|---|---|
| Zero lag, foreground | Analysis using the astrophysically allowed alignment of detector data, including propagation delays tested by the search. Foreground contains actual noise plus any signals. In stochastic searches “astrophysical foreground” can instead denote an unresolved source population. |
| Time slide, time shift, nonzero lag | Relative shift of detector data intended to destroy physical coincidences while retaining representative noise. Shift choice, segment boundaries and reused single-detector triggers affect validity and uncertainty. |
| Background livetime, background exposure, $T_{\rm bg}$ | Sum of valid search durations over the background realizations. It controls the empirical count-to-rate conversion. Reusing the same data in many shifts does not create that many independent observing years. |
| Accidental coincidence, foreground contamination | An accidental coincidence is a chance association. A true signal can contribute single-detector triggers to a shifted background through accidental pairings. Document inclusion and removal of known signals. |
| False-alarm rate, FAR | Expected rate of noise events at least as significant as the threshold. A simple estimate is exceedance count divided by $T_{\rm bg}$. Report tie, finite-count, category and trials conventions, in events per unit live time. |
| Inverse false-alarm rate, iFAR, IFAR | Reciprocal of the cumulative FAR. An iFAR of 50 yr corresponds to 0.02 noise events per year under the calibrated selection. It is neither the foreground duration nor an event's probability of astrophysical origin. |
| False-alarm probability, FAP | Probability under the noise hypothesis of at least one event as significant as the observed threshold in the stated search. For a homogeneous Poisson rate $r$ over live time $T$, it is $1-\exp(-rT)$. |
| Local significance, global significance, trials factor | Local significance conditions on a fixed test. Global significance accounts for all tested opportunities entering the reported claim. Correlations among templates, times, classes or pipelines affect the correction. |
| Loudest event, loudest-background event | Maximum retained event rank in the specified sample. Label foreground or background, observing support and selection. Its value depends on the realized noise and available exposure. |
| Percentile threshold, quantile | Score below which a stated fraction of a defined sample falls. Name the sampling unit (event, pixel or window maximum). Converting that fraction to events/year needs a count rate or a window model. |
| Operating point, fixed FAR | A chosen threshold on a search statistic with a declared false-alarm cost. Comparing efficiencies at fixed FAR requires separate calibration of each method's rank at the same event rate. |
| Background-limited significance | With no louder background event the observed count is zero. Report exposure and a bounded iFAR or statistical upper bound on the rate using a declared convention. Extrapolation beyond the empirical range introduces a tail model. |
| Candidate, event, detection | A candidate passes a declared selection and can require follow-up. “Event” may denote a pipeline event or a catalog object. Reserve “detection” for the study's stated scientific claim after assessing significance, instrumental evidence and selection. |
| False dismissal probability, missed-signal probability | Probability that the declared signal population fails the event selection. It equals one minus detection efficiency under the same conditioning. Quote source strength and operating point. |
| Probability of astrophysical origin, $p_{\rm astro}$ | Probability that a candidate belongs to a signal population under specified signal/noise rates and ranking densities. A noise-tail p-value addresses a different conditional question. |
| On-source, off-source | In a triggered search the on-source window may contain a counterpart. Representative off-source windows estimate noise and support tuning or injections. Document duration, trial construction, trigger timing and sky uncertainty. |

## Injection populations and sensitivity

Biwer et al. describe physical injections. The O4a search and challenge specify different recovery conventions. Population-weighted quantities depend on the injection proposal and the source-rate model. [PAPER-BIWER-HARDWARE, §§II–IV](https://arxiv.org/pdf/1612.07864v1) · [PAPER-SUTTON-2013, §§II–III](https://arxiv.org/pdf/1304.0210v1) · [PAPER-LVK-LONG-O4A, §§IV–VI, Figs. 3–4, Table I](https://arxiv.org/pdf/2507.12282v2) · [PAPER-ESSICK-O4-INJECTIONS, §§II–V, App. C](https://arxiv.org/pdf/2508.10638v3) · [PAPER-SCHAFER-MLGWSC1, §II C](https://arxiv.org/pdf/2209.11146v1)

| Term and aliases | Definition and reporting usage |
|---|---|
| Software injection, hardware injection | Software injection adds a simulated detector response at a specified processing stage. Hardware injection actuates the instrument to emulate a strain disturbance. The insertion point determines which calibration, sensing or analysis stages are tested. |
| Injection campaign, waveform family | A campaign is a collection of signals with known parameters and an explicit placement distribution. A family encodes common waveform assumptions such as sine-Gaussian, band-limited noise, eccentric CBC or magnetar spin-down. Name waveform versions and sampled ranges. |
| Antenna pattern, antenna factors, $F_+,F_\times$ | Detector coefficients projecting source polarizations into measured strain after the appropriate geometric time delay. They depend on sky location, polarization convention and observation time. |
| Isotropic sky, isotropic orientation | For an isotropic sky, right ascension and **sine of declination** are independent uniform draws on their respective ranges. Equivalently, the cosine of colatitude is uniform. For an isotropic axis relative to the line of sight, **cosine of inclination** is uniform. O4a long v2 §V prints “cosine of the declination.” The published wording alone leaves the implemented draw uncertain. |
| Root-sum-square strain, $h_{\rm rss}$ | Square root of the integral over time of $h_+^2+h_\times^2$ for the two polarizations evaluated at the observer before detector projection, in strain/√Hz. A detector-projected root-sum-square strain uses a different integrand. State the polarizations included. |
| Optimal SNR, recovered SNR, network SNR | Optimal single-detector SNR is the predicted noise-weighted waveform norm. Recovered SNR depends on the observed data and pipeline fit. For independent site noises, optimal network SNR is the quadrature sum of optimal site SNRs. A reweighted network rank has its own definition. |
| Recovery window, injection matching | Time, frequency or parameter tolerances that associate retained events with injected truths. Require the rank threshold too. Count each eligible injection once and address ambiguous or accidental matches. |
| Detection efficiency, recovery fraction, $P_{\rm det}$ | Probability of recovery conditional on signal population, selection and usable data. The empirical numerator is recovered eligible injections and the denominator is all eligible injections, including misses before the final ranking stage. |
| 50% sensitivity, $h_{\rm rss}^{50\%}$, SNR50 | Input amplitude or specified input SNR at which the fitted or interpolated efficiency reaches one half at the chosen FAR. State fit, waveform, uncertainty and treatment of thresholds beyond the sampled range. |
| Horizon distance | Distance at which a specified optimal-location/orientation source reaches an adopted SNR in a given detector or network. A sky- and inclination-averaged range, and a 50%-recovery distance, use different averaging or crossing rules. |
| Sensitive volume, volume-equivalent sensitive distance | For a local isotropic population, $V=4\pi\int r^2\epsilon(r)\,dr$. The radius of a sphere with that volume is $(3V/4\pi)^{1/3}$. Both inherit the signal population, threshold and efficiency support. |
| Sensitive distance, $D_{50}$, volume-equivalent radius | Davis et al. call the distance at 50% recovery “sensitive distance.” MLGWSC-1 uses the radius of a sphere with the measured sensitive volume. Label the estimator explicitly. [PAPER-DAVIS-DETCHAR, §5.2](https://arxiv.org/pdf/2101.11673v3) · [PAPER-SCHAFER-MLGWSC1, §II C](https://arxiv.org/pdf/2209.11146v1) |
| Sensitive spacetime volume, surveyed volume-time, $\langle VT\rangle$ | Detection efficiency integrated over observing time and population-weighted volume. For a rate per source-frame time use the appropriate redshift time-dilation factor. Units include Gpc³ yr. |
| Selection function, selection effects | Probability of inclusion given physical parameters and the observing experiment. A distribution of detected masses or distances folds intrinsic rates with selection and measurement uncertainty. |
| Injection weight, effective sample size | Importance weight adjusts an injection proposal to the target population where their supports overlap. A few dominant weights increase uncertainty. State the effective-sample-size definition and full draw-count normalization. |
| Rate upper limit, exclusion distance | A rate limit bounds a population rate under a counting model and exposure. A triggered distance exclusion is the distance at which a specified fraction of assumed counterparts would exceed the observed threshold. Give the confidence construction and population for either result. |

## Learned searches and evaluation units

MLGWSC-1 defines event-level evaluation and a comparison across noise datasets. Mishra et al. describe classifier tuning and the final cWB event ranking. The segmentation concept supplies definitions at pixel level. [PAPER-SCHAFER-MLGWSC1, §§II–III, V, Table IV](https://arxiv.org/pdf/2209.11146v1) · [PAPER-MISHRA-2021, §§III–V, App. C](https://arxiv.org/pdf/2105.04739v1) · [Pixel-level segmentation and scale](../ML-SEGMENT-001.md)

| Term and aliases | Definition and reporting usage |
|---|---|
| Training set, validation set | Training data fit model parameters. Validation data select configurations or stopping criteria. Repeated selection on a dataset makes performance measured on the same dataset optimistic. Record splits by physical noise interval and injection identity. |
| Calibration set, independent background | Data used to map the **final event rank** to a noise rate or selected operating point. Distinguish this use of “calibration” from instrument response calibration and from calibrating class probabilities. |
| Test set, held-out epoch | Data reserved for assessment after freezing analysis choices. A fresh random window need not be independent if adjacent windows share detector samples, injected waveforms or preprocessing estimates. |
| Data leakage, injection leakage | Information about evaluation examples enters development, directly or through duplicated noise, overlapping windows, shared source realizations or fitted preprocessing. Splitting augmented copies of one injected example across splits can inflate recovery. |
| Augmentation, domain shift | Augmentation generates training variants under selected transformations. Domain shift is a change in the data distribution, for example from simulated stationary noise to real glitching epochs. State which invariances and noise regimes were tested. |
| Segmentation, intersection over union (IoU), Dice coefficient | Pixelwise localization of a target mask. IoU is intersection size divided by union size, Dice is twice the intersection size divided by the sum of the two mask sizes. Report empty-mask handling. Event counting requires clustering and a matching criterion. |
| Pixel-level score, event-level score | A score on a single time–frequency cell describes local evidence. A search ranks clustered events after network consistency tests and vetoes. A high pixel score cannot be read as a calibrated FAR. |
| Receiver operating characteristic, ROC, AUC | ROC plots true-positive fraction against false-positive fraction over thresholds on a defined trial population. AUC is area under that curve. A window-level false-positive fraction needs window cadence and event construction before it can inform an event rate. |
| Precision, recall, precision–recall curve | Precision is the signal fraction among flagged examples and depends on class prevalence. Recall is the recovered fraction among labeled signals. State whether the denominator includes all injections or only those surviving an upstream trigger generator. |
| End-to-end event sensitivity | Probability a signal survives every processing and event-selection step at a specified noise rate. Apply the same foreground search to injections and the same event formation to noise, including any trials and coincidence cuts. |

## Compact binaries and parameter inference

GWTC-2 gives O3a search and PE usage. The inference reference defines posterior intervals, evidence and population selection. [PAPER-GWTC2-O3A, §§IV–V, VII, App. A](https://arxiv.org/pdf/2010.14527v3) · [PAPER-THRANE-TALBOT-2019, §§2–5, Apps. A–E](https://arxiv.org/pdf/1809.02293v9)

| Term and aliases | Definition and reporting usage |
|---|---|
| CBC, BBH, BNS, NSBH | Compact binary coalescence encompasses binary black hole, binary neutron star and neutron star–black hole systems. Label an injection's component types as input assumptions. Source classification of a candidate can be uncertain. |
| Template bank, mismatch | Discrete collection of model waveforms used in a search. Mismatch describes loss of normalized match under specified maximizations and noise weighting. A bank's coverage depends on parameter bounds, PSD and waveform approximant. |
| Matched filter | Noise-weighted correlation of strain with a template, normalized according to the adopted spectrum and amplitude convention. A search maximizes or marginalizes over trials and applies consistency tests before assigning significance. |
| Signal-consistency test, reduced $\chi^2$, reweighted SNR | A consistency statistic evaluates how the measured response departs from the template's expected distribution, for instance across frequency bands. Reweighted SNR penalizes suspect triggers. Specify the pipeline formula; an elevated value can also reflect waveform mismatch. |
| Chirp mass, $\mathcal M$ | $(m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$, the mass combination governing the leading inspiral phase evolution. State detector or source frame and mass units. |
| Detector-frame mass, redshifted mass, source-frame mass | In cosmological propagation $m_{\rm det}=(1+z)m_{\rm src}$. The phasing constrains redshifted masses. Converting to source masses requires redshift information or a distance–redshift model. |
| Effective inspiral spin, $\chi_{\rm eff}$ | Mass-weighted mean of component dimensionless spin projections along the orbital angular momentum. Specify the component masses and reference convention, particularly for precessing systems. |
| Intrinsic and extrinsic parameters | Intrinsic parameters such as masses and spins determine the binary dynamics. Sky position, distance, orientation and arrival time determine projection and scale. Give the coordinates and priors used for the particular waveform family. |
| Likelihood, prior, posterior | The likelihood assigns a data density conditional on parameters and a model. The prior weights parameter space before these data. Their normalized product is the posterior. A uniform prior in one coordinate need not be uniform after transformation. |
| Evidence, marginal likelihood, Bayes factor | Evidence integrates the likelihood over a model's parameter prior. A Bayes factor is the ratio of two evidences for the same data. To report posterior odds also specify prior model odds. |
| Nuisance parameter, marginalization | A nuisance parameter affects the measurement but is outside the current estimand. Marginalization integrates over it with its measure. Maximizing over it yields a profile quantity with different inferential meaning. |
| Credible interval, confidence interval | A credible interval contains a stated posterior probability under the data model and prior. A frequentist confidence procedure covers the true value at its nominal rate in its defined repeated experiment. Identify the construction for either. |
| Maximum likelihood, maximum a posteriori (MAP), posterior median | Maximum likelihood selects a point maximizing the likelihood. MAP maximizes posterior density in the specified coordinates. A one-dimensional posterior median splits its marginalized probability mass in half. Identify which estimator a quoted best fit represents. |
| Waveform systematic, model uncertainty | Change in inference associated with imperfect or competing waveform descriptions. Compare supported models at common prior and calibration assumptions and identify whether intervals are model-specific or model-averaged. |

## Noise subtraction and environmental coupling

Driggers and Vajente treat coupling into strain. The Virgo study uses ground tilt as a measured target. Badaracco and Harms use a modeled gravitational target. [PAPER-DRIGGERS-O2, §§II–IV, Eqs. (1)–(5)](https://arxiv.org/pdf/1806.00532v1) · [PAPER-VAJENTE-2020, §§III–IV](https://arxiv.org/pdf/1911.09083v3) · [PAPER-KOLEY-ADAPTIVE, §§II–VI, Eq. (19), Table I](https://arxiv.org/pdf/2404.13170v1) · [PAPER-BADARACCO-2019, §§2–4](https://arxiv.org/pdf/1903.07936v1)

| Term and aliases | Definition and reporting usage |
|---|---|
| Witness channel, target channel | A witness measures a disturbance used to predict contamination. The target contains the quantity to be cleaned, such as calibrated strain or tilt. Identify units, acquisition response, physical coupling and possible signal leakage. |
| Transfer function, coupling function | A frequency-dependent response from a specified input to an output, including phase, with output/input units. A measured environmental coupling or upper bound from an excitation has a frequency range and amplitude regime. |
| Wiener filter, linear minimum mean-square predictor | Filter minimizing expected squared residual for the admitted linear predictors and assumed second moments. Correlated witnesses require a joint covariance, and coefficient estimation consumes data. Give the constraints on causality and tap length. |
| Adaptive filter, NLMS, RLS | A filter that updates its coefficients over time. Normalized least mean squares rescales a gradient update by input power; recursive least squares updates a weighted least-squares fit. Score predictions with the information available at the claimed output time. |
| Residual spectrum, subtraction factor | Spectrum of the target minus its predicted contamination. Report residual and original units and state which is the numerator. A factor four reduction in power corresponds to a factor two reduction in amplitude. |
| Witness leakage, signal preservation | If an astrophysical perturbation enters a witness, subtraction can reduce or distort the desired signal. Check signal gain, phase or recovered parameters with an injection control that traverses the relevant coupling. |
| Newtonian noise, NN, gravity-gradient noise | Direct gravitational forcing from fluctuating nearby density distributions. A seismometer measures local mechanical motion. Predicting its associated NN requires a field–gravity coupling model and geometry. |
| Proxy target, site characterization | A proxy such as the Virgo tiltmeter permits filter comparisons on a measured seismic channel. Site characterization estimates the actual spatial correlations used in array design. Neither by itself measures a change in gravitational-wave strain sensitivity. |
| Sensor self-noise, sensor array | Self-noise limits a sensor's ability to witness a common disturbance. An array's benefit depends on spatial coverage, redundant correlations, sensor orientation and target coupling. Quote the frequency band and field assumptions of an array optimum. |

## Persistent signals, stochastic backgrounds and multimessenger searches

The O3 CW paper uses several pipeline-specific detection statistics and upper-limit conventions. The isotropic search defines its spectral estimator, reference frequency and priors. The O2 GRB paper sets model- and messenger-specific on-source windows. [PAPER-LVK-CW-O3, §§II–IV, Tables I–V, Figs. 9–12](https://arxiv.org/pdf/2201.00697v1) · [PAPER-LVK-ISOTROPIC-O3, §§II–IV, Eqs. (1)–(8), Tables I–II](https://arxiv.org/pdf/2101.12130v1) · [PAPER-LVC-GRB-O2, §§2–5, Table 1](https://arxiv.org/pdf/1907.01443v3)

| Term and aliases | Definition and reporting usage |
|---|---|
| Continuous wave, CW, intrinsic amplitude $h_0$ | A long-lived source, commonly a rotating neutron star, can produce a nearly periodic strain whose observed phase evolves. $h_0$ specifies model amplitude before projection. Give polarization and inclination conventions and assumed phase evolution. |
| Targeted, directed, all-sky search | CW terminology distinguishes a source with timing information, a known sky position with uncertain spin evolution, and a sky-wide search. The covered parameter space determines template count, trials and sensitivity. |
| Barycentering, Doppler modulation, spindown | Detector motion changes phase relative to a solar-system-barycentric source model. Correct for sky-dependent delay and search the allowed intrinsic frequency derivatives about a stated reference epoch. |
| Short Fourier transform, SFT, coherence time | An SFT represents a finite stretch of data in frequency. Coherence time is the duration across which a phase relation is retained. It can span multiple SFTs. Give both durations when they differ. |
| Semi-coherent search, Hough transform, $\mathcal F$-statistic | A semi-coherent search combines shorter coherent results without tracking phase across all segments. Hough methods accumulate evidence along parameterized frequency tracks. The coherent $\mathcal F$ statistic maximizes likelihood over amplitude parameters. |
| CW outlier, follow-up | A surviving parameter-space candidate requiring line checks, multi-detector consistency or longer coherent integration. Report follow-up stages, vetoes and the significance of the final surviving population. |
| Sensitivity depth, $\mathcal D$, CW upper limit | Depth is $\sqrt{S_h}/h_0$ in Hz$^{-1/2}$ at a stated detection efficiency or upper-limit construction. An upper-limit curve depends on subband, noise weighting, sky, polarization and exclusions. |
| SGWB, stochastic gravitational-wave background | A GW field described statistically rather than by individually fitted sources. Specify sky distribution, polarization spectrum and frequency model. Astrophysical and cosmological contributions can coexist. |
| Fractional energy density spectrum, $\Omega_{\rm GW}(f)$ | GW energy density per logarithmic frequency divided by critical energy density. Dimensionless. A power-law limit requires its reference frequency, slope and assumed Hubble constant. |
| Baseline, overlap reduction function, ORF, $\gamma(f)$ | A baseline is a detector pair. The ORF weights their response to a specified stochastic sky/polarization model as a function of frequency. Zeros reduce sensitivity at those frequencies. |
| Cross-correlation estimator, point estimate, upper limit | A baseline cross spectrum is normalized and weighted to estimate the background. A noisy point estimate can be negative. A Bayesian upper limit is a posterior quantile under the stated prior; include statistical uncertainty on the point estimate. |
| Correlated environmental noise, Schumann resonances | Common environmental fields can correlate noise across distant sites. Global electromagnetic resonances are one example. Magnetometer coherence and uncertain magnetic coupling must be propagated before attributing correlated strain to a GW background. |
| External trigger, GRB, $T_{90}$ | A gamma-ray burst supplies an external trigger time and sky localization. $T_{90}$ is the interval enclosing the central 90% of the measured gamma-ray counts under the instrument's convention. It can inform the selected GW window. |
| Distance exclusion, $D_{90}$, ensemble test | A per-trigger $D_{90}$ uses source-model injections and the actual loudest on-source event for that trigger. An ensemble p-value combines information from a declared set of GRBs and has its own null calibration. |

## Third-generation forecasts

The terms below follow a proposed triangular-detector mock data challenge. The truth catalog and assumed instrument response are part of the evidence. [PAPER-REGIMBAU-ET-MDC, §§II–IV, Figs. 3, 5–7](https://arxiv.org/pdf/1201.3563v2)

| Term and aliases | Definition and reporting usage |
|---|---|
| Third generation, 3G, Einstein Telescope (ET) | Proposed ground-based instruments with design sensitivities different from operating interferometers. Identify design curve, network geometry, low-frequency cutoff and population before quoting a forecast. |
| Mock data challenge, MDC | Analysis of supplied simulated data under a disclosed or blinded source and noise specification. Measured recovery in the challenge supports claims under those assumptions. Report the exact injection truth, matching rule and search bandwidth used for grading. |
| ET null stream, triangular null combination | In the ideal co-located equal-arm triangular response model, oriented readouts can be combined to cancel tensor GW response. Its noise includes cross terms when instrument noises correlate. Inferring individual detector PSDs requires additional assumptions. |
| Unresolved foreground, overlapping signals | Sources below individual resolution can contribute aggregate power. Overlapping signals can also yield ambiguous truth matches or residual power after subtraction. State which sources enter the modeled background, subtraction or matching recipe. |

**Mathematical index.** [PSD estimates](../DSP-PSD-001.md) · [Dependence between time slides](../BURST-SLIDES-001.md) · [Trials](../STAT-TRIALS-001.md) · [Root-sum-square strain](../PHY-HRSS-001.md) · [Range and volume](../BURST-RANGE-001.md) · [From triggers to event efficiency](../BURST-TRIGGERROC-001.md) · [Wiener projection](../NOISE-WIENER-001.md) · [CW amplitude maximization](../CW-FSTAT-001.md) · [Overlap reduction function](../SGWB-ORF-001.md) · [ET noise identifiability](../ET-NULLPSD-001.md)

## Related references

- [DSP-PSD-001](../DSP-PSD-001.md)
- [BURST-SLIDES-001](../BURST-SLIDES-001.md)
- [STAT-TRIALS-001](../STAT-TRIALS-001.md)
- [PHY-HRSS-001](../PHY-HRSS-001.md)
- [BURST-RANGE-001](../BURST-RANGE-001.md)
- [BURST-TRIGGERROC-001](../BURST-TRIGGERROC-001.md)
- [ML-SEGMENT-001](../ML-SEGMENT-001.md)
- [NOISE-WIENER-001](../NOISE-WIENER-001.md)
- [CW-FSTAT-001](../CW-FSTAT-001.md)
- [SGWB-ORF-001](../SGWB-ORF-001.md)
- [ET-NULLPSD-001](../ET-NULLPSD-001.md)
