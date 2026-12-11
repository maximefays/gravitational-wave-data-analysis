# VAL-UNIFIED-001 · A latent common signal in the covariance likelihood

The experiment exercises three independent predictions of the stochastic-background entries. It uses synthetic real samples and an idealized pair of right-angle interferometers. Reproduce in the development workspace with `python validation/numerical/VAL-UNIFIED-001.py`. The matching JSON configuration fixes the seed, nuisance variances, injection variance, trial count, angular grids and thresholds. The results JSON records software versions and SHA-256 values of the script and configuration.

- For \(D=\mathrm{diag}(2,3)\), \(q=0.75\), and \(d=(-0.3,1.2)\), numerical integration over the latent common waveform gave normalized density 0.039772178969358106. The direct bivariate covariance density gave 0.03977217896935812.
- In 40,000 trials of 12 independent sample pairs, cross power at \(q=0\) had sample mean 0.00226 (Monte Carlo SE 0.00354) and variance 0.4976 (SE 0.0040), against 0 and 0.5. At \(q=0.75\) the mean was 0.7547 (SE 0.00476) and variance 0.9009 (SE 0.00725), against 0.75 and 0.90625. Signal and noise-only trials reuse the underlying noise draws, so the two checks are paired. The variance uncertainty uses empirical dispersion of the squared centered trial estimates. Both conditions met the configured six-SE agreement criterion.
- Assigning the entire common-mode covariance to instrumental noise produced an identical covariance matrix. Since both centered models are Gaussian this proves observational equivalence in the toy design. Additional samples narrow the uncertainty on the total covariance while preserving the ambiguity of its origin.
- A 32-by-64 angular rule returned 0.40000000000000124 for the unnormalized co-located auto-overlap and 0.3255513826650146 for a second interferometer rotated by 0.31 rad, versus \(2/5\) and \((2/5)\cos(0.62)\). A vertical baseline with dimensionless phase 1.3 produced a Hermitian overlap matrix with smallest eigenvalue 0.2050.

All five grouped checks passed. The experiment conditions on the variance and geometry and does not measure significance after a search. Sky integration covered one axisymmetric phase geometry and a synthetic response, with no measurement of the actual detectors' transfer functions.

Portable evidence files: [Experimental configuration for VAL-UNIFIED-001](VAL-UNIFIED-001.json) · [Recorded results for VAL-UNIFIED-001](VAL-UNIFIED-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
