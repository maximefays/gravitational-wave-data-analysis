# VAL-GLITCH-NOISE-001 · Coherence evidence, seismic phase and gravity subtraction

The study uses three fixed designs. One integrates model likelihoods, one samples complex seismic coefficients, and one independently evaluates an angular field on a grid. Each result refers to the assumptions of its own design.

| Quantity | Prediction or source value | Independent result |
|---|---:|---:|
| Log coherent/glitch evidence, (3,3) | 1.310826 from Gaussian convolution | 1.310826 from direct quadrature |
| Log coherent/glitch evidence, (3,−3) | −6.689174 from Gaussian convolution | −6.689174 from direct quadrature |
| Real seismic cross power, unit transfers | 0 | 0.00300 ± 0.00200 |
| Real seismic cross power, second transfer +i | 0.6 | 0.60130 ± 0.00292 |
| Real seismic cross power, second transfer −i | −0.6 | −0.60130 ± 0.00292 |
| One-mass body-wave strain-power ratio at 6 versus 3 Hz | 1/16 at fixed displacement PSD | 0.0625 |
| One vertical witness at +0.30 wavelengths | 0.330474 by the Bessel covariance | 0.330474 by plane-wave quadrature |
| Add a second witness at −0.28 wavelengths | 0.039437 by the Bessel covariance | 0.039437 by plane-wave quadrature |

**Coherent and glitch hypotheses.** The two observations are real, unit-noise coefficients at a fixed time, waveform shape and sky. Each detector has a marginal amplitude prior with standard deviation 2. A coherent hypothesis shares one signed amplitude. A glitch hypothesis uses independent amplitudes. Both data vectors have zero residual in a full-rank unrestricted two-polarization fit. Different restricted evidence ratios arise from integrating the two amplitude priors. Integration agrees with the predictive normal-density ratio within \(10^{-10}\) in log units. Wavelet birth/death sampling and real trigger selection are outside this calculation. [Cornish & Littenberg, §§3, 6](https://arxiv.org/abs/1410.3835v3)

**Seismic cross spectrum.** Each of 80,000 draws has two zero-mean proper complex coefficients with unit autospectra and \(S_{12}=+0.6i\), with the conjugate on the second index. The sensor draws are independent across realizations. Transfer cases reuse the same draws, and the quoted uncertainty is one Monte Carlo standard error of each real sample mean. The predefined tolerance is five standard errors. Propagating the fixed displacement spectrum \(10^{-18}\) m²/Hz, bulk density \(2800\) kg/m³, compressional fraction \(1/3\), Newton's constant \(6.67430\times10^{-11}\) SI, and arm length 10 km gives a one-mass strain spectrum \(9.7080\times10^{-44}\) per Hz at 3 Hz. There is no measured site spectrum or mirror-pair multiplicity in this synthetic check. [Janssens et al., Eqs. (6), (8)–(12)](https://arxiv.org/abs/2206.06809v2)

**Witness geometry.** Both witnesses lie along the horizontal acceleration axis. Their independent displacement self-noise powers are \(1/10^2\) of the field displacement power. At 1,024 equally spaced azimuths, compare the modeled acceleration response with the weighted sum of the vertical plane-wave responses, then add predicted sensor self-noise. The residual agrees with the Bessel-kernel calculation within \(2\times10^{-16}\). On p. 105 of the 2019 journal revision the paragraph beneath Eq. (205) gives 0.38 and 0.09 for these positions and amplitude SNR. Neither rounded value is reproduced. The saved record preserves both comparisons separately from the eight fixture checks. The author’s figure-generation settings remain unverified. [Harms, §7.1.2, Eqs. (202)–(205)](https://doi.org/10.1007/s41114-019-0022-2)

Run `.venv/bin/python validation/numerical/VAL-GLITCH-NOISE-001.py` from the repository root. Supply `--output` and a filename for a separate record. The configuration fixes PCG64 seed 2026121110, coefficients, geometry, SNR, tolerances and simulated sample count. The record includes environment and input hashes. All eight fixture checks passed. The experiment sets no detection threshold and measures no false-alarm probability.

Portable evidence files: [Study design and reproducible settings](VAL-GLITCH-NOISE-001.json) · [Recorded checks and numerical comparisons](VAL-GLITCH-NOISE-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
