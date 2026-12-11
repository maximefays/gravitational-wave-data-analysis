# VAL-ROBEY-001 · Detection probability with independent covariance training

A finite training set changes both the probability of detecting a matched signal and the response to a signal exactly orthogonal in the population noise metric. With two detector coefficients and a 1% single-trial false-alarm probability, increasing the number of training vectors from four to 64 raised the measured detection probability of a matched signal of squared whitened norm ten from 36.97% to 92.97%. The corresponding orthogonal signal crossed threshold 10.75% and 1.83% of the time. The oracle filter's orthogonal crossing probability is exactly 1%. [Robey et al., Eqs. (23)–(35)](https://doi.org/10.1109/7.135446)

## Calculation in common coordinates

Let the independent noise-only training scatter be W, with K columns and N complex coordinates. Whiten using the population covariance and rotate the look direction onto the first axis for this distributional calculation. Write the whitened primary as (u,v), with deterministic mean (μ₁,μ₂), and let a = |μ₁|², c = ‖μ₂‖². Denote the first training row by r and the remaining N−1 rows by D. The Schur complement G = r(I − Dᴴ(DDᴴ)⁻¹D)rᴴ has unit-scale Gamma law with L = K−N+1 complex dimensions. Its training residual is independent of the fit coefficients and of the primary. Block inversion expresses the gain with averaged covariance W/K as K|u − rDᴴ(DDᴴ)⁻¹v|²/G.

Conditional on D and v, the regression term subtracted from u is centered proper complex Gaussian with variance vᴴ(DDᴴ)⁻¹v. Define ρ = 1/(1+vᴴ(DDᴴ)⁻¹v). Conditional on ρ, the scaled residual √ρ [u − rDᴴ(DDᴴ)⁻¹v] has unit complex variance and mean √ρ μ₁. Consequently the conditional power for threshold t is the survival of a noncentral F with (2,2L) degrees of freedom and noncentrality 2ρa, evaluated at Lρt/K. Integrating out G here is essential. Treating the squared complex amplitude as a two-degree-of-freedom chi-square without its factor of two changes power.

By unitary invariance of DDᴴ, rotate v onto its first axis conditional on v. The inverse diagonal argument from the central derivation in ADAPT-001 then gives vᴴ(DDᴴ)⁻¹v distributed as ‖v‖²/H with H an independent Gamma(L+1,1) variate. The noncentral length ‖v‖² is a Poisson(c) mixture of Gamma(N−1+j,1), obtained from the complex Gaussian noncentral chi-square. Conditional on j, ρ is therefore Beta(L+1,N−1+j). This recovers the source's Eq. (30). Even when a=0, c>0 changes the law of ρ. For matched signals c=0. For the noise-only control a=c=0, and the conditional survival reduces to (1+ρt/K)⁻ᴸ. Fixed N, a, c and K→∞ give ρ→1, G/K→1 and the oracle limit. These probabilities average over a newly trained filter and primary in every trial.

## Fixed-design experiment

The configuration uses an imaginary cross covariance of +0.5 in the first row and second column. A lower Cholesky factor maps the chosen white coordinates into two correlated observations. All signals, training sizes, thresholds and Monte Carlo acceptance limits are specified in the configuration. The mean is known zero under the null. The response is the first column of that Cholesky factor. The direct calculation draws fresh K independent proper complex Gaussian secondary columns and a separate primary in each of 50,000 trials per training size. It forms the full matrix and applies the existing adaptive gain routine. The five mean choices reuse draws within a training size, so the recorded uncertainties are marginal. Each trial has one response, one bin and one score per detector model.

The two analytic calculations evaluate the conditional integral by the source's finite binomial sum in Eqs. (33)–(35) and by the noncentral F tail above. Both use a 48-node Gauss–Jacobi rule for the beta expectation and truncate the Poisson mixture at omitted probability ≤10⁻¹³. Their largest absolute difference across the 15 cases was 3.9 × 10⁻¹⁶. Direct draws test the shared quadrature and the two underlying laws together. The known-covariance control uses its exact exponential null threshold log(100) and noncentral chi-square power with noncentrality 2a. The finite-training thresholds use the independent null survival in VAL-ADAPT-001, solved before evaluating any signal.

| K | Threshold | Noise hits | Matched a=4 | Matched a=10 | Partial a=2.5, c=7.5 | Orthogonal c=10 |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 20.4294 | 480 | 5,881 | 18,483 | 8,178 | 5,373 |
| 16 | 6.1629 | 483 | 18,656 | 43,234 | 13,151 | 2,615 |
| 64 | 4.9321 | 502 | 22,966 | 46,483 | 13,589 | 915 |

Every count has denominator 50,000. For K=4 the predicted fractions for the last three signal columns are 0.36992, 0.16313 and 0.10704. The independent oracle predictions for those same columns are 0.94225, 0.27336 and 0.01000. The saved output includes exact binomial 95% marginal intervals and two-sided p-values for each measured fraction. All 30 binomial comparisons passed the configured 0.0001 minimum p-value, and all 15 formula comparisons passed. These experiments treat the signal as deterministic. Receiver patterns, fluctuating targets, signal-contaminated training, a shared frozen fit across observations, and real-strain event rates are outside the measured population.

Reproduce with `.venv/bin/python validation/numerical/VAL-ROBEY-001.py`. Use `--output` to write the result separately.

Portable evidence files: [Signal and independent training configurations](VAL-ROBEY-001.json) · [Predicted power and measured injection recovery](VAL-ROBEY-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
