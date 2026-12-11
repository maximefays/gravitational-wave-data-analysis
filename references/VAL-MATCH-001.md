# VAL-MATCH-001 · Fixed-phase SNR and linear-amplitude rank

IMPL-MATCH-001 transforms real strain to physical positive-frequency Fourier coefficients, then weights and separates quadratures. We generated 30,000 rectangular 33-sample records at 128 Hz with independent time-domain noise of standard deviation 0.6 in arbitrary strain units. The interior one-sided PSD was \(2(0.6)^2/128\). A cosine injection had prescribed SNR 2.25 by its directly computed time-domain norm. The design contained a sine, cosine and exactly redundant scaled cosine. All settings and the PCG64 seed are in the corresponding JSON configuration.

| Test | Analytic mean | Empirical mean | Maximum CDF difference |
|---|---:|---:|---:|
| Signed z under zero mean | 0 | 0.00605 | 0.00472 |
| Signed z under injection | 2.25 | 2.25605 | 0.00472 |
| Twice F under zero mean | 2 | 1.99275 | 0.00447 |
| Twice F under injection | 7.0625 | 7.08247 | 0.00458 |

The measured rank was two. The predicted laws were unit normals centered at zero and 2.25, and chi-square laws on two real degrees of freedom with noncentralities 0 and 5.0625. Each CDF difference was below the prespecified DKW bound 0.01285 at per-test \(\alpha=10^{-4}\). Comparisons reuse the same noise draws, so the familywise upper bound on a false rejection for the four CDF checks is \(4\times10^{-4}\) without an independence assumption. Four unit tests also covered odd/even record lengths, omitted endpoints, a duplicate template, signed SNR, and invalid inputs.

From the development root run the Python driver in validation/numerical/VAL-MATCH-001.py. The experiment records versions and code/configuration hashes. It tests a fixed phase, time, template and known white PSD. Whitening error, time scans, injections into recorded strain and real CW calibration were not evaluated.

Portable evidence files: [Matched-filter experiment configuration](VAL-MATCH-001.json) · [Measured distributions of signed SNR and twice the profiled statistic](VAL-MATCH-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
