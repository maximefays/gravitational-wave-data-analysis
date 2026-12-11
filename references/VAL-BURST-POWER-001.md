# VAL-BURST-POWER-001 · A fixed FFT tile and a search over two tiles

A quarter-second rectangular record sampled at 128 Hz has spacing 4 Hz. The tile \([8,20)\) Hz consists of indices 2, 3 and 4, with six independent real quadratures under iid unit-variance Gaussian sample noise. The known interior one-sided PSD is \(2/128\) in sample-amplitude²/Hz. IMPL-MATCH-001 converts the physical FFT to standardized real and imaginary coordinates. The statistic is their summed square. The threshold is chosen analytically before simulation. [Source design, arXiv v1, Secs. II and IV.A](https://arxiv.org/abs/gr-qc/0008066v1)

| Test on 80,000 records | Threshold | Predicted probability | Crossings | Measured probability and pointwise exact 95% interval |
|---|---:|---:|---:|---:|
| Fixed tile, noise | 16.81189 | 1.000% | 776 | 0.970% [0.903%, 1.040%] |
| Fixed tile, 12 Hz cosine, projected squared SNR 10 | 16.81189 | 40.554% | 32,294 | 40.368% [40.027%, 40.708%] |
| Maximum of two independent tiles, noise | 16.81189 | 1.990% | 1,579 | 1.974% [1.878%, 2.073%] |
| Same maximum with its own 1% threshold | 18.54137 | 1.000% | 783 | 0.979% [0.912%, 1.049%] |

The second tile \([24,36)\) Hz uses distinct bins from the same real noise record. Interior quadratures of these disjoint DFT modes are independent under the stated model. For a common per-tile tail \(p\), the pair tail is \(2p-p^2\). The rows share noise draws and each row counts independent records. All four two-sided exact binomial comparisons passed the configured \(10^{-5}\) p-value floor. This experiment uses synthetic noise, a known flat PSD and fixed bins. The paper's recursive colored-noise experiment is a different design.

**Rank and signal controls.** Six cosine/sine columns plus a duplicate cosine yielded rank six in an independent SVD fit. A pure 48 Hz cosine of squared SNR 10 left \(2.57\times10^{-29}\) squared SNR in the selected tile. Adding it to the 12 Hz signal left the deterministic fitted energy at 10 within \(10^{-13}\). This test uses on-grid sinusoids and a rectangular record. Off-grid sinusoids generally leak into retained bins.

**Source check.** At zero signal the \(n=0\) term of arXiv v1 Eq. (2.21), p. 6, is a unit-scale gamma density evaluated at \(E/2\). Its integral over \(dE\) at real dimension six is 2.000000 (quadrature error estimate \(4.25\times10^{-11}\)); multiplying by the change-of-variable factor \(1/2\) gives 1.000000. The numerical record retains the failed unit-mass comparison for the printed series. The experiment uses the normalized central and noncentral laws. [Preprint display](https://arxiv.org/pdf/gr-qc/0008066v1#page=6)

**Reproduction.** Run the repository command `.venv/bin/python validation/numerical/VAL-BURST-POWER-001.py`. Add `--output /path/to/record.json` to preserve the saved record. The configuration fixes PCG64 seed 2026121103, the FFT grid, noise variance, signal power, search and test size. The results include counts, exact intervals, environment and hashes of code and configuration.

Portable evidence files: [Study configuration and conditioning](VAL-BURST-POWER-001.json) · [Measurements, uncertainty and software environment](VAL-BURST-POWER-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
