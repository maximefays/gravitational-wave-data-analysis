# VAL-DSP-001 · Discrete spectral normalization

For lengths 127 and 128, simulated 4096 independent real circulant Gaussian records per length at 512 Hz. The prescribed folded density is \(g_k(2\times 10^{-45})[1+(f_k/50\,\mathrm{Hz})^2]\) strain²/Hz. PCG64 seed 190811170, versions, input hashes and measured uncertainties are recorded with the results. Each check uses uncertainty across independent *records*. The six-standard-error tolerance is a regression diagnostic.

| Quantity | Expected | N = 127, mean ± Monte Carlo SE | N = 128, mean ± Monte Carlo SE |
|---|---:|---:|---:|
| Whitened time-domain mean square | 1 | 1.00088 ± 0.00198 | 1.00148 ± 0.00196 |
| Whitened adjacent time-sample product | 0 | 0.00034 ± 0.00137 | 0.00011 ± 0.00137 |
| Normalized adjacent-bin real cross product after periodic Hann taper | −2/3 | −0.6689 ± 0.0136 | −0.6659 ± 0.0130 |

All 12 checks passed including DC, bin 12 and the final folded bin. Only the even length's final bin is real Nyquist. Four additional unit tests cover deterministic Parseval identities versus SciPy, the analytic circulant covariance, known white scale, endpoint policy and input errors. The experiment assumes a known PSD and Gaussian ensemble. Neither its sampling error nor its agreement covers on-source noise estimation or detector nonstationarity.

In a source checkout, run `python validation/numerical/check_spectral.py` from the repository root. The command records environment and code fingerprints. The project also stores a separate GWOSC single-record Parseval test in VAL-DSP-H1. [LVC detector-noise guide, §§3–4.1](https://arxiv.org/abs/1908.11170v3)

Portable evidence files: [Spectral simulation design](VAL-DSP-001.json) · [Recorded odd/even spectral simulation results](VAL-DSP-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
