# VAL-NET-001 · Fixed network likelihood and failure of fixed-noise calibration

This seeded experiment tests a Gaussian model in coefficient space. One repetition is an independent complex data vector. The resulting probabilities are per trial. No observing time, detector data or empirical astrophysical population enters the calculation.

## Reproduce

From the repository root with its NumPy/SciPy environment active, run:

~~~sh
python -m unittest discover -s implementations/tests
python validation/numerical/check_network.py
~~~

Configuration and generator seed are in validation/numerical/VAL-NET-001.json. Full counts, software versions, SHA-256 digests of the config, implementation and driver, and binomial intervals are in validation/numerical/VAL-NET-001-results.json. Set --output to a separate file to preserve the recorded result when using a different environment.

## Controlled network

Use three sites, two complex amplitudes and the known, positive-definite covariance in the config, including a nonzero imaginary cross spectrum. Generate 60,000 vectors with independent real and imaginary normal coordinates, variance \(1/2\) each, then multiply by the Cholesky factor. Add a fixed response-consistent mean to the same vectors for the paired alternative-hypothesis comparison. For each of four prespecified marginal distributions, compare the empirical CDF of twice the energy with its exact central or noncentral chi-square CDF. The Dvoretzky–Kiefer–Wolfowitz bound at per-comparison \(\alpha=10^{-4}\) is 0.009085. Tests reuse data, so a joint false rejection bound for these four checks is at most \(4\times10^{-4}\) by the union bound.

| Quantity | Expected mean | Observed mean | Maximum CDF error |
|---|---:|---:|---:|
| \(2E_s,\ H_0\) | 4 | 4.01169 | 0.00338 |
| \(2E_n,\ H_0\) | 2 | 2.00422 | 0.00425 |
| \(2E_s,\ H_1\) | 9.86098 | 9.90062 | 0.00498 |
| \(2E_n,\ H_1\) | 2 | 2.00422 | 0.00425 |

For the matched injection the noncentrality in \(2E_s\) is 5.86098 and it is zero in \(2E_n\). Identical paired null results are expected from exact cancellation.

## Deliberate departures and a source conflict

- **Sky-selection analogue.** At threshold \(\ln100\) for one rank-one complex subspace, 634/60,000 draws crossed (0.01057, exact 95% interval 0.00976–0.01142). With two orthogonal trial subspaces, 1,250 crossed (0.02083, interval 0.01971–0.02201). Their exact probabilities are 0.01 and 0.0199. An actual sky grid contains correlated subspaces.
- **Estimated noise.** Four independent scalar noise powers estimated the variance at each trial. The nominal 1% known-variance threshold accepted 2,765/60,000 noise realizations (0.04608, interval 0.04442–0.04779). The exact finite-training tail is 0.04669.
- **Variance audit.** For the aligned-pair, single-site transient of amplitude 3 in BURST-VETO-001, the measured variance of cross energy was \(5.0386\pm0.0345\). The uncertainty is the standard deviation of 60 independent batch variances divided by \(\sqrt{60}\). The independent analytical prediction is 5.0, versus 0.5 from Eq. (44) as printed. No source ROC was reproduced.

All eight recorded checks passed their configured bounds. The tail checks use five binomial standard deviations, and the moment audit uses five batch standard errors. Seven unit tests cover phase and polarization invariance, direct generalized least squares, rank zero/one/two, batch shapes, ridge bias, diagonal vetoes, complex noise covariance and invalid inputs. Statistical test success establishes agreement at the tested sample sizes. The physical response, realistic spectrum estimation, dependent pixels, weak signals at very small false-alarm probabilities and actual detector glitch populations need additional experiments. [PAPER-CHATTERJI-2006](https://arxiv.org/abs/gr-qc/0605002v2)

Portable evidence files: [Experiment configuration](VAL-NET-001.json) · [Recorded experimental results](VAL-NET-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
