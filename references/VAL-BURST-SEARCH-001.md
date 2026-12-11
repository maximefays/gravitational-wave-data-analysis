# VAL-BURST-SEARCH-001 · Fixed clusters, segment flags and a delay–track search

The study has six grouped checks. Two compare signal and null projections, two apply a segment glitch flag, one checks Fourier-duration mismatch, and one tests search calibration against independent noise maps. All six groups passed. The entire study is synthetic.

## Signal and glitch controls

With unit independent site noise as the whitening metric and response (1,1), the noiseless matched vector (1,1) and the equal-power one-site vector (√2,0) give (signal, null, diagonal null) energies (2,0,1) and (1,1,1). This exercises the existing network projection implementation at one predetermined sky position. X-Pipeline estimates cut parameters on off-source clusters and injections. [Sutton et al.](https://arxiv.org/abs/0908.3665v2)

A separate 64-bin segment uses unit site and pair efficiencies and eight unit-power reference segments. Four bins have amplitude 32 in the first detector with unit quadrature-phase amplitude in the second. The signed, normalized auto-power difference falls in the positive glitch window in 6.25% of bins. The stationarity ratios are 64.9375 and 1, flagging the segment. Equal coherent amplitudes at both sites in these bins produce zero imbalance and retain it. These deterministic cases test the algebra and conjunction of Eqs. (8), (10)–(12); signal safety and lost livetime in detector data need additional experiments. [Prestegard et al.](https://arxiv.org/abs/1111.1631v2)

## Fourier duration

A linear chirp demodulated at its midpoint frequency has phase π times the drift rate times time squared. A rectangular FFT therefore puts a fraction of its energy in the center bin given by a squared Fresnel integral. At 2 Hz/s, 4096 samples/s and durations 0.5, 1 and 2 s, the FFT fractions are 0.986373, 0.800305 and 0.089081. Each agrees with independent numerical quadrature within 10⁻⁶. A cross-power track can continue across many such segments without estimating the absolute carrier phase between them. The calculation measures center-bin power for this chirp only. [Thrane et al.](https://arxiv.org/abs/1012.2150v3)

## Search trial and uncertainty

Each noise map contains eight time steps and two frequencies (100, 150 Hz). Independently sample proper complex unit-variance coefficients for both detectors in every cell. Each normalized cross product is √2 times the conjugate of the first coefficient times the second. Use the arithmetic mean of its delay-rotated real parts along a track. The first track uses 100 Hz throughout. The second uses the same first four cells, switching to 150 Hz for the last four. Trial delays are 0 and 3 ms. No random template draw, data-dependent mask, PSD fit or overlapping window enters this experiment. [Thrane & Coughlin, Eqs. (5)–(8)](https://arxiv.org/abs/1401.8060v1)

For each search, freeze its 19,800th smallest maximum from 19,999 independent calibration maps. Counts below use 80,000 fresh maps and a strict crossing. A map triggers at most once. The searches share the maps within each split.

| Search | Own cutoff | At fixed single-track cutoff | At own cutoff (pointwise exact 95% interval) |
|---|---:|---:|---:|
| One track, one delay | 0.83640 | 929 (1.1613%) | 929 (1.0882%–1.2379%) |
| Two tracks, one delay | 0.93526 | 1,694 (2.1175%) | 903 (1.0567%–1.2044%) |
| Two tracks, two delays | 1.02849 | 3,359 (4.1988%) | 971 (1.1390%–1.2920%) |

The last column conditions on the fitted cutoff. The joint search's 971 crossings (1.21375%) exceed the nominal 1%. Finite calibration makes the true continuous-score tail of this order statistic vary as Beta(200,19800). Averaging over that draw gives a beta-binomial 95% prediction interval of **681–927** crossings and a 99.99% acceptance interval of **576–1,066**. Both the single-search count of 929 and joint-search count of 971 exceed the ordinary 95% predictive range; all three counts lie inside the configured wider interval. The test records the deviations without retuning the seed or cutoffs.

For the known-PSD model, conditional on the first complex coefficient, one real cross quadrature is Gaussian with variance equal to that coefficient's squared magnitude. Averaging over its unit exponential power gives a Laplace variable with scale 1/√2. Each eight-pixel sum thus equals the difference of two independent Gamma(8,1/√2) variables in distribution. Integrating their tails gives 1.1016% at the realized single-track cutoff (two-sided exact binomial p = 0.108). Using the four shared independent pixels gives covariance 4/64 = 0.06250 for the two zero-delay means; the simulated moment was 0.06264 ± 0.00053 Monte Carlo standard error. The four track–delay scores are dependent.

Run `.venv/bin/python validation/numerical/VAL-BURST-SEARCH-001.py` from the repository root. Add `--output` and a filename to preserve the saved result. The adjacent configuration fixes the PCG64 seed and study design. The output supplies software versions, input hashes, interval endpoints, test predictions and counts. Probabilities are per independent noise map. Actual event rates require the search livetime, trigger definition and background.

Portable evidence files: [Study design and reproducible settings](VAL-BURST-SEARCH-001.json) · [Recorded checks and numerical comparisons](VAL-BURST-SEARCH-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
