# VAL-OVERLAP-001 · A second source in the presence of a fitted first source

At a fixed 1% single-trial false-alarm probability, the same second-source amplitude was detectable in 66.69% of trials when the two normalized templates were orthogonal, in 21.65% at overlap 0.8, and in 1.69% at overlap 0.99. This experiment isolates the role of template overlap in the iterative global-fit strategy illustrated by Speri et al. It uses synthetic real Gaussian coordinates. [Speri et al., pp. 1359–1360, Fig. 2](https://doi.org/10.1038/s41550-022-01849-y)

## Design and predictions

Use three independent unit-normal coordinates and two unit response columns \(u=(1,0,0)\), \(v=(c,\sqrt{1-c^2},0)\). Observe \(y=a u+b v+\epsilon\) with \(a=2\). The null fixes \(b=0\) while the alternative injects \(b=3\). Both fits profile \(a\). The unit signed-amplitude templates, covariance, response and two-sided direction of the test are fixed before scoring. The identifiable test projects \(y\) on the component of \(v\) perpendicular to \(u\), normalizes to unit noise variance, then squares. The likelihood gain expressed as twice the log ratio has law \(\chi^2_1\) under the null and \(\chi^2_1(9(1-c^2))\) under injection. The 1% threshold is 6.63490 at all three full-rank overlaps. At \(c=1\) there is no incremental degree of freedom and the second source has no separately identifiable test.

The original fixed-size ensemble uses NumPy PCG64 seed 2026121108. Draw 60,000 vectors per overlap and reuse noise within each null/injection pair. Use NumPy's pseudoinverse with relative singular-value cutoff \(10^{-12}\) for the joint amplitudes. Direct residual-norm improvement and the projected-component score agree on the first 32 records per full-rank case. The separate noiseless coordinate descent starts at zero amplitudes, updates the first then the second, and repeats for eight complete sweeps. It tests recovery of the joint optimum. No PSD or thresholds are fitted, and no search over templates enters this experiment.

| Overlap \(c\) | Noise crossings / 60,000 | Injected crossings / 60,000 | Predicted injected probability | Predicted variance of either joint amplitude | Error fraction left after 8 sweeps |
|---:|---:|---:|---:|---:|---:|
| 0 | 637 | 40,012 | 0.66428 | 1 | 0 |
| 0.8 | 619 | 12,990 | 0.21893 | 2.7778 | 0.02815 |
| 0.99 | 569 | 1,016 | 0.01703 | 50.2513 | 0.85146 |
| 1 | — | — | — | Individual amplitudes unidentified | 1 |

The record gives the exact 95% binomial interval on each rate. Sampling checks use five Monte Carlo standard errors for the means, variances and binomial fractions. The variance comparison uses the Gaussian sample-variance standard deviation. Deterministic comparisons use absolute tolerance \(10^{-10}\). All 31 checks passed. For identical columns and total amplitude five, the minimum-norm solver returns \((2.5,2.5)\) and sequential fitting from zero returns \((5,0)\); both give the same fitted data. A small residual alone cannot demonstrate that the individual amplitudes have been recovered.

Run the project Python on validation/numerical/VAL-OVERLAP-001.py from the repository root. The configuration, result, input hashes and software versions are stored beside it. The limit concerns fixed whitened waveforms and a real signed amplitude. A physical LISA search would also include unknown source count, phase evolution, uncertainty in the noise spectrum and selection over waveforms. Its detection probability requires separate calibration.

Portable evidence files: [Template overlaps, injection amplitudes and validation settings](VAL-OVERLAP-001.json) · [Joint-fit and residual-subtraction checks](VAL-OVERLAP-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
