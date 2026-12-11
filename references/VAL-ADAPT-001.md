# VAL-ADAPT-001 · Calibrating a network gain with a fitted covariance

At the known-covariance 1% threshold, 22,968 of 100,000 noise trials crossed threshold when three independent columns estimated the covariance. Including the scored column among the three gave zero crossings. The inclusive gain is bounded by three, below the threshold of 4.60517. With 128 columns the corresponding fractions were 1.160% and 0.953%.

## Paired simulation

Each trial draws a scored column and \(K\) independent off-source columns at one fixed interior bin of a two-detector network. All columns have zero known mean and the same proper complex Gaussian distribution. In the Cireddu example \(C_{11}=C_{22}=1\), \(C_{12}=+i/2\), \(C_{21}=-i/2\), and the fixed response is \(f=(1,1)^T\). The simulated columns have coefficient units (strain s for a physical strain DFT). The one-sided spectrum is \(S=2\Delta f\,C\) with \(\Delta f=1/4\) Hz. The null mean, bin, response and detector count are fixed before drawing data.

The first fit uses all \(K\) off-source columns. The second keeps the first \(K-1\) off-source columns and replaces the last with the scored observation \(x\). Both form \(V=\sum_j y_j y_j^\dagger/K\) under the null. Both then use the same dimensionless gain

\[
T=\frac{|f^\dagger V^{-1}x|^2}{f^\dagger V^{-1}f}.
\]

The code factors each \(V\) by Cholesky and projects the whitened observation onto the normalized whitened response. A fresh covariance and a fresh observation are drawn on **every** trial. The two fits are paired within a trial. Different trials, training sizes and the calibration and evaluation ensembles are independent. The only parameter search is the unrestricted complex signal amplitude in this one direction. No covariance is re-estimated after subtracting the fitted signal.

## Applying the known-covariance threshold

With the true covariance the gain has a unit exponential null distribution. Applying its threshold \(-\log(0.01)\) to the estimated-covariance gains gives these single-trial probabilities. The analytical predictions use the two-detector null laws in ADAPT-001-derivation. Intervals are pointwise exact 95% binomial intervals for 100,000 evaluation trials per row.

| Training columns \(K\) | Off-source prediction | Off-source measured [95% interval] | Inclusive prediction | Inclusive measured [95% interval] |
|---:|---:|---:|---:|---:|
| 3 | 23.235% | 22.968% [22.708%, 23.230%] | 0% | 0% [0%, 0.00369%] |
| 8 | 5.819% | 5.762% [5.618%, 5.908%] | 0.248% | 0.268% [0.237%, 0.302%] |
| 32 | 1.756% | 1.738% [1.658%, 1.821%] | 0.809% | 0.819% [0.764%, 0.877%] |
| 128 | 1.163% | 1.160% [1.095%, 1.228%] | 0.953% | 0.953% [0.894%, 1.015%] |

The independent fit produces a heavier tail at this threshold. For the inclusive fit the squared projection is a fraction of the fitted sample energy and its gain lies in \([0,K]\). At \(K=3\) the zero inclusive probability follows exactly from this bound. Its displayed upper confidence limit describes what the zero observed count alone could establish. The off-source \(K=3\) prediction fell just above its pointwise interval. Its exact two-sided binomial test gave \(p=0.0456\), above the configured failure threshold of \(10^{-5}\). The numerical record retains this comparison.

## Calibrating each fit at 1%

For the independent two-detector fit the script numerically inverts \(E[(1+tB/K)^{-(K-1)}]\) at 0.01 with \(B\sim\mathrm{Beta}(K,1)\). For the inclusive fit the analytic threshold is \(K(1-0.01^{1/(K-1)})\). A second calibration sorts 99,999 independent noise scores for each fit and freezes the 99,000th smallest value. Every evaluation uses a strict threshold crossing. Each count below is out of 100,000 fresh noise trials.

| \(K\) | Fit | Analytical cutoff | Count at analytical cutoff | Empirical cutoff | Count at empirical cutoff |
|---:|---|---:|---:|---:|---:|
| 3 | Off-source | 42.9806 | 998 | 43.3431 | 985 |
| 3 | Inclusive | 2.7000 | 959 | 2.6959 | 983 |
| 8 | Off-source | 8.6616 | 1,004 | 8.6666 | 1,003 |
| 8 | Inclusive | 3.8564 | 1,003 | 3.8594 | 1,000 |
| 32 | Off-source | 5.2969 | 1,005 | 5.3149 | 987 |
| 32 | Inclusive | 4.4175 | 1,008 | 4.4118 | 1,014 |
| 128 | Off-source | 4.7642 | 1,003 | 4.7708 | 992 |
| 128 | Inclusive | 4.5583 | 999 | 4.5705 | 988 |

For an empirical threshold its realized tail probability varies across calibration ensembles. Under a continuous score distribution this probability has law \(\mathrm{Beta}(1000,99000)\). Mixing the evaluation binomial count over this law gives a central 95% prediction interval of **914–1,089 crossings**. The numerical record also supplies a conditional binomial interval for each realized threshold. For example, 985 crossings at the three-column off-source empirical cutoff give 0.925%–1.048%. Counts for different cutoffs on the same evaluation draws are dependent.

## Controls and scope

The Cireddu phase fixture \(x=(1,i)^T\) returned gain 3, or \(1/3\) with the cross spectrum transposed. A direct sum of outer products followed by the existing network SVD agreed with both covariance-fit gains on a separate fixture to within \(10^{-14}\). On the four evaluation ensembles the known-covariance exponential control gave 996, 964, 999 and 986 crossings. The VAL-SUBSPACE-001 known-shape, unknown-scalar control has one added complex dimension and one residual complex dimension here. Its ratio of projected to residual energy has an \(F_{2,2}\) law and 1% threshold 99. The corresponding counts were 988, 975, 1,004 and 976. These controls reuse the scored vectors in each ensemble. [Cireddu et al., corrected likelihood](https://arxiv.org/abs/2312.14614v3) · [Scharf and Friedlander, matched subspace detectors](https://doi.org/10.1109/78.301849)

These trials measure a per-trial probability averaged over training sets and scored vectors. Reusing one estimated covariance for a long observation conditions on that particular fit. Overlapping Fourier segments, a varying spectrum, searches over templates, and clustered noise events require their own calibration. The experiment contains synthetic noise only and measures neither signal efficiency nor an event rate per observing hour.

## Reproduction

Run `.venv/bin/python validation/numerical/VAL-ADAPT-001.py` from the repository root. The command reads the adjacent configuration and the VAL-CIREDDU-001 fixture. Pass `--output` with another path for a separate record. The result includes the PCG64 seed, environment, hashes of all configuration and code inputs, counts, thresholds, exact intervals and tail tests. For each of four training sizes the script checks six deterministic-threshold operating points, two empirical thresholds and the inclusive upper bound. An additional deterministic fixture covers phase and projection agreement. All 37 checks passed. The acceptance cutoff for each tail test is \(p\ge10^{-5}\). The 32 stochastic tests have a family-wise false-failure probability bounded by \(0.00032\) under their null predictions.

Portable evidence files: [Gaussian calibration and evaluation design](VAL-ADAPT-001.json) · [Thresholds, exceedance counts and finite-sample uncertainty](VAL-ADAPT-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
