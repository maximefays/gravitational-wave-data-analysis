# VAL-SUBSPACE-001 · A fixed nuisance subspace in a detector-network fit

The experiment compares two fits at the same bin, signal response, interference response and noise covariance shape. Under the null the mean is an arbitrary element of the interference space. Under the alternative an unrestricted signal amplitude is fitted as well. Scharf and Friedlander analyze real Gaussian observations, including known and unknown noise level. The complex calculation here extends the linear-subspace case to proper complex Fourier coefficients with unrestricted complex amplitudes. [Journal article](https://doi.org/10.1109/78.301849)

## What is measured

Let the shape be \(C_0=LL^H\), the true covariance \(\sigma^2 C_0\), and the residual energies \(R_0,R_1\) be squared norms in the shape-whitened coordinates under the two hypotheses. Define \(G=R_0-R_1\), \(p\) as the difference in fitted ranks, and \(\nu\) as the residual dimension of the joint model. Orthogonal projectors onto the added signal space and the joint residual space have disjoint ranges. For Gaussian noise their energies are independent. If \(b=1\) for real samples and \(b=2\) for proper complex samples, the known-scale statistic \(bG/\sigma^2\) has a central \(\chi^2_{bp}\) null law. For unknown scalar scale, \((G/p)/(R_1/\nu)\) has an \(F_{bp,b\nu}\) null law for positive \(p,\nu\). Under a fixed signal, the noncentrality in each numerator is \(b\) times the squared added mean norm divided by \(\sigma^2\).

The synthetic observation has four coordinates in common arbitrary amplitude units. In shape-whitened coordinates the nuisance direction is \(e_1\) and the signal direction is \(e_1+e_2\) (real) or \(ie_1+e_2\) (complex). The configured lower triangular factor maps these directions and the data into detector coordinates. Its complex version gives \((C_0)_{12}=0.3-0.4i\). Both fits call the same network Cholesky/SVD routine as NET-PROJ-001. A separate calculation constructs the whitener from the shape's eigendecomposition, fits each hypothesis by least squares and forms residuals explicitly.

For the complex data fixture, least squares gives \(R_0=11,\ R_1=6\). The network calculation gives \(G=5\) and \(F=5/3\). For a pure nuisance input \(2e_1\) in whitened coordinates, a fit using only the signal column assigns it signal energy 2. Including the nuisance under both hypotheses gives zero added energy. A separate rank check sets the signal equal to the nuisance. The joint fit then adds zero dimensions and the energy gain is zero to rounding accuracy. The ratio has no added degrees of freedom in that case.

## Single-trial calibration

Each field uses 60,000 independent noise draws from a PCG64 stream seeded with 19940842, \(\sigma=1.7\), fixed nuisance amplitude 2, \(p=1\) and \(\nu=2\). The injected signal has amplitude 1.25 in the configured signal column. Each threshold is the analytic 99th percentile under its fixed null. The shape control multiplies the true variance along \(e_2\) by four while keeping the fitted weight and threshold fixed. Its ratio has distribution \(4F_{bp,b\nu}\). No sky, time, subspace or threshold is selected from the draws.

| Field and condition | Nominal test | Predicted exceedance | Observed fraction |
|---|---|---:|---:|
| Real, null | Known scale | 1.000% | 602/60000 |
| Real, null | Unknown scalar scale | 1.000% | 582/60000 |
| Complex, null | Known scale | 1.000% | 604/60000 |
| Complex, null | Unknown scalar scale | 1.000% | 620/60000 |
| Real, injection | Known scale | 3.331% | 2021/60000 |
| Real, injection | Unknown scalar scale | 1.531% | 898/60000 |
| Complex, injection | Known scale | 4.349% | 2617/60000 |
| Complex, injection | Unknown scalar scale | 2.062% | 1277/60000 |
| Real, altered covariance shape | Unknown scalar scale | 3.829% | 2301/60000 |
| Complex, altered covariance shape | Unknown scalar scale | 9.467% | 5765/60000 |

For the altered complex shape, the observed exceedance was 9.608% with an exact 95% binomial interval of 9.374%–9.847%. Scalar normalization cancels a common multiplier of the covariance. Relative variance along the added signal direction survives division by the residual energy. Estimating a full covariance matrix from independent training data requires a separate sampling model. The recorded interval covers sampling error for this four-coordinate experiment.

## Known direction with a one-sided amplitude

A separate deterministic check examines the mixture in the 1994 journal Eq. (5.14). For a standardized signed score \(Z\sim N(a,1)\), fitting a nonnegative amplitude gives \(T=\max(0,Z)^2\). With positive score cut 1, the rejection region is \(Z>1\). Direct integration of the Gaussian density at \(a=1\) gives 0.5 (estimated quadrature error \(4.5\times10^{-14}\)). Weighting the full noncentral \(\chi^2_1(1)\) tail by \(\Phi(1)\), as the displayed mixture implies, gives 0.4398130770. At \(a=0\) both calculations give 0.1586552539. Squaring a Gaussian score with nonzero mean couples magnitude and sign. This check concerns the power of the displayed one-sided statistic. The multirank simulations above fit unrestricted amplitudes. [Scharf and Friedlander, Sec. V](https://doi.org/10.1109/78.301849)

## Reproduction

From the repository root run `.venv/bin/python validation/numerical/VAL-SUBSPACE-001.py`. The adjacent JSON configuration sets the design and tolerances. The results file records all deterministic comparisons and all ten operating points, with exact 95% intervals and binomial test probabilities. Each operating point passes if its exact two-sided binomial test against its analytic probability gives \(p\ge10^{-4}\). Paired tests reuse draws within each field. A union bound gives a probability of at most 0.001 for falsely failing any of these ten checks under their respective predictions. The recorded environment includes hashes of the configuration, driver and network implementation. Pass `--output` to retain the original result file during a rerun.

Portable evidence files: [Matched-subspace calibration design and seed](VAL-SUBSPACE-001.json) · [Matched-subspace calibration results](VAL-SUBSPACE-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
