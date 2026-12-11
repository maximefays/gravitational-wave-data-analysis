# VAL-INSTRUMENT-ML-001 · Readout calibration, witness safety and morphology transfer

Run the study with the project Python and module path shown below. The source configuration fixes the seed, trial counts and two predetermined rankings. The result records environment, input hashes, conditional predictions and uncertainty. All eleven checks passed.

~~~sh
.venv/bin/python validation/numerical/VAL-INSTRUMENT-ML-001.py
~~~

## Instrument response

For one complex differential-arm feedback measurement use \(e=C(x_{\rm free}-Ke)\). Taking the error and control contributions together recovers the injected \(10^{-21}\) dimensionless strain to relative floating-point accuracy. For the selected complex loop gain, the error channel alone retains 0.12527 of the displacement amplitude. At 1 kHz a 16 microsecond offset gives 5.76 degrees of phase, or 0.10049 relative complex error, without changing its magnitude. The check is deterministic. The transfer functions are synthetic. [Aasi et al.](https://doi.org/10.1088/0264-9381/32/7/074001)

## A witnessed modulation

Each of two independent epochs contains 32,768 independent unit-variance Gaussian carrier samples, with a slow sign alternating in 256-sample blocks and independent irreducible Gaussian noise of SD 0.3. The true strain-equivalent readout in normalized units has coupling \(1+0.8m\). Coefficients fitted in the first epoch are fixed when evaluating the second. Conditional on coefficients, a test sample at each sign has variance \(v_\pm=0.3^2+(\delta a\pm\delta b)^2\); the analytic standard error of its mean squared residual over both signs is \(\sqrt{(v_+^2+v_-^2)/N}\).

| Inputs | Test mean squared residual | Conditional prediction | Monte Carlo SE |
|---|---:|---:|---:|
| Carrier alone | 0.74099 | 0.73006 | 0.00570 |
| Carrier and its product with modulation | 0.08998 | 0.09001 | 0.00070 |

In the same held-out record a sinusoid occupies one positive-modulation block. Differencing the cleaned injected and uninjected records passes unit amplitude if the witness is insensitive. Adding a signal component of relative amplitude 0.2 to the carrier, with products recomputed, gives response 0.63919. This equals \(1-0.2(\hat a+\hat b)\) for the frozen coefficients, while their noise-only validation loss is identical in both signal-transfer scenarios. The difference is deterministic conditional on the fit. [Vajente et al.](https://doi.org/10.1103/physrevd.101.042003)

## A morphology-dependent ranking

Each trial has one candidate, a scalar unit-variance Gaussian score (mean zero under noise and two for both signal populations), and a morphology flag independent of the score within each class. The learnt preference is represented by a fixed binary gate. No classifier training enters this control. Both thresholds are fixed by the exact null law. For 1% target probability the unconstrained threshold is 2.32635, while requiring the flag with noise prevalence 0.25 permits 1.75069. For signal flag prevalence \(p\), gated detection probability becomes \(p\overline\Phi(1.75069-2)\).

| Class and flag probability | Baseline crossings / 100,000 | Gated crossings / 100,000 | Predicted baseline / gated probability |
|---|---:|---:|---:|
| Noise, 0.25 | 1,033 | 1,026 | 0.0100 / 0.0100 |
| Favoured morphology, 0.9 | 36,990 | 53,665 | 0.3721 / 0.5386 |
| Unfavoured morphology, 0.1 | 37,236 | 6,003 | 0.3721 / 0.0598 |

The two rankings operate on paired candidates within each row. Each cross-class sample is independent. The result includes Wilson 95% marginal intervals, and each simulated probability falls within the configured analytic-agreement tolerance of 4.5 Monte Carlo standard errors. The experiment has no injection preselection, trial-to-time conversion, astrophysical waveform bank or XGBoost fit. Its transfer counterexample concerns class-conditioned efficiency at matched noise probability. [Mishra et al.](https://doi.org/10.1103/physrevd.104.023014) · [Cuoco et al.](https://doi.org/10.1007/s41114-024-00055-8)

Portable evidence files: [Feedback, injection and population fixtures](VAL-INSTRUMENT-ML-001.json) · [Recovered strain and conditional detection efficiencies](VAL-INSTRUMENT-ML-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
