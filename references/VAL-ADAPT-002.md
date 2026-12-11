# VAL-ADAPT-002 · False alarms when two gains share a fitted covariance

A 1% threshold for the maximum of two gains with known covariance gave **78,525 false alarms in 250,000 noise pairs (31.410%)** when three off-source vectors supplied the covariance. When the fit used the two scored vectors and one off-source vector, the same search gave **zero crossings**. The design-specific 1% thresholds gave 2,519 and 2,492 crossings, respectively.

## What counts as one trial

Draw \(K+2\) independent two-detector vectors at one interior frequency from a zero-mean proper complex Gaussian with \(C_{11}=C_{22}=1\) and \(C_{12}=+i/2\). Use the last two vectors as the scored pair. The fixed response is \(f=(1,1)^T\). For each vector, separately profile one unrestricted complex amplitude and calculate the dimensionless gain \(T=|f^H V^{-1}x|^2/(f^H V^{-1}f)\). A pair triggers once if its larger gain strictly exceeds the cutoff.

Each fit uses \(V=YY^H/K\), held fixed for both scores. The off-source fit uses the first \(K\) vectors. The inclusive fit replaces two of these vectors with the scored pair, keeping \(K-2\) off-source vectors in common. A fresh pair and training set are drawn for each trial. The cells represent independent observations with identical covariance and response. The search makes no further choices of sky, template or frequency.

## Transferring the known-covariance cutoff

With known \(C\), the two gains are independent unit exponentials. A 1% probability of at least one crossing gives cutoff \(t_0=-\log(1-\sqrt{0.99})=5.295808\). Each measured percentage below uses 250,000 evaluation pairs. Brackets give pointwise exact binomial 95% confidence intervals in percent.

| Training vectors | Off-source prediction | Off-source measured [95% CI] | Inclusive prediction | Inclusive measured [95% CI] |
|---:|---:|---:|---:|---:|
| 3 | 31.5065% | 31.4100 [31.2281, 31.5924] | 0% | 0 [0, 0.0015] |
| 8 | 7.8200% | 7.8464 [7.7413, 7.9525] | 0.1008% | 0.0928 [0.0813, 0.1055] |
| 32 | 1.9833% | 1.9388 [1.8851, 1.9936] | 0.7330% | 0.7304 [0.6974, 0.7646] |
| 128 | 1.2043% | 1.1964 [1.1542, 1.2398] | 0.9326% | 0.9176 [0.8806, 0.9557] |

## Calibrating the maximum

Write \(S(t)\) for the corresponding single-vector survival. Given the off-source fit, each cell crosses with probability \(q\) and the two events are independent, so their joint probability over fits is \(E[q^2]=S(2t)\). For an inclusive fit, the \(K\) gains divided by \(K\) are uniform on the simplex. Requiring two fixed coordinates to exceed \(t/K\) leaves a volume fraction \(S(2t)=(1-2t/K)_+^{K-1}\). In either design the maximum has tail \(2S(t)-S(2t)\). ADAPT-002-derivation gives the full calculation and numerical thresholds.

| \(K\) | Fit | Analytical cutoff | Measured at analytical cutoff | Empirical cutoff | Measured at empirical cutoff |
|---:|---|---:|---:|---:|---:|
| 3 | Off-source | 58.5401 | 1.0076% | 58.9407 | 0.9960% |
| 3 | Inclusive | 2.7879 | 0.9968% | 2.7801 | 1.0684% |
| 8 | Off-source | 10.5014 | 0.9992% | 10.5944 | 0.9636% |
| 8 | Inclusive | 4.2471 | 0.9624% | 4.2203 | 1.0132% |
| 32 | Off-source | 6.1596 | 0.9964% | 6.0891 | 1.0540% |
| 32 | Inclusive | 5.0266 | 0.9880% | 4.9883 | 1.0308% |
| 128 | Off-source | 5.4932 | 0.9916% | 5.4854 | 1.0008% |
| 128 | Inclusive | 5.2283 | 0.9864% | 5.2249 | 0.9892% |

For each empirical cutoff, freeze the 99,000th smallest maximum from 99,999 independent calibration pairs. Its true crossing probability varies across calibration draws as \(\mathrm{Beta}(1000,99000)\). The exact binomial intervals in the record condition on that realized cutoff. Averaging over calibration gives a beta-binomial 95% prediction interval of 2,320–2,685 crossings in evaluation. All eight empirical counts fall within it. At \(K=3\) the inclusive count of 2,671 gives a conditional interval of 1.0285%–1.1095%, illustrating the effect of threshold estimation.

Calibrating the individual cells and treating them as independent still leaves an error. For \(K=3\) the off-source cutoff calculated that way is 63.6774 and admits 0.8628% of pairs (95% interval 0.8269%–0.8998%). An unusually high conditional crossing probability affects both cells. At a separate threshold giving each cell a 20% marginal crossing probability, both crossed together in **8.6884%** of off-source pairs and **0%** of inclusive pairs. Independent crossings would give 4%. In the inclusive case the two required gains would sum to more than three.

## Controls and reproduction

The fixed Cireddu example gave a gain of 3 with the stated cross-spectrum orientation and \(1/3\) with the transpose. For the known-covariance maximum, 2,477–2,593 pairs crossed the 1% threshold across the four ensembles. The matched-subspace control fits a scalar noise level within each cell using its one complex residual dimension. Its ratio has an \(F_{2,2}\) null law. The 1% threshold for the larger of two independent ratios is 198.4987 and gave 2,457–2,510 crossings. The explicit outer-product calculation and network projection reproduced all four gains in a two-vector fixture within \(1.34\times10^{-15}\). [Matched-subspace control](VAL-SUBSPACE-001.md)

Run `.venv/bin/python validation/numerical/VAL-ADAPT-002.py` from the repository root. Add `--output` and a filename to preserve the saved results. The configuration fixes PCG64 seed 2026121102 and separates streams by \(K\) and calibration or evaluation phase. All 54 checks passed. The result records code hashes, environment, counts, intervals and tests. Different methods and cutoffs applied to the same pairs have correlated counts. These ensemble probabilities describe a two-observation Gaussian noise search. Detection efficiency, a long observation with one frozen off-source fit, and an event rate per observing hour require separate measurements.

Portable evidence files: [Two-vector calibration and evaluation design](VAL-ADAPT-002.json) · [Shared-fit thresholds, crossing counts and uncertainty](VAL-ADAPT-002-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
