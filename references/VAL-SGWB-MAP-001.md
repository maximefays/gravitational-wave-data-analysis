# VAL-SGWB-MAP-001 · A two-pixel stochastic sky map

An equal-response pair measures only the sum of two antipodal pixel powers when their relative phase vanishes. For injected powers (0.16, 0.04), its expected minimum-norm reconstruction was (0.10, 0.10). Adding a second baseline state with opposite quarter-cycle phases gave ensemble means (0.16015, 0.03956), with Monte Carlo standard errors (0.00054, 0.00053). Both states together have rank two. Adding an instrumental mean with the first pixel's signature leaves rank two for three unknown amplitudes.

## Detector ensemble

The two real parameters \(p_+,p_-\) represent integrated pixel powers in normalized one-sided spectral units. Unit auto-noise PSD fixes the power unit. The response magnitudes, pixel areas and polarization normalization have been absorbed into the powers, and the spectral shape at the chosen frequency is one. These are idealized baseline states. State \(j\) has an expected cross spectrum \(c_j=p_+e^{i\phi_j}+p_-e^{-i\phi_j}\), with \(\phi_1=0\) and \(\phi_2=\pi/2\). Independent sky modes with unit magnitude in both channels add \(p_++p_-\) to each auto PSD. Thus \(a=1+p_++p_-\), and the signal-plus-noise spectral matrix has diagonal \(a\) and upper off-diagonal \(c_j\). The simulation draws fresh proper complex Gaussian two-detector vectors of this covariance. The physical Fourier scale \((2/\tau)^{1/2}\) is already absorbed into each vector. The measured cross spectrum is the mean of \(L=32\) products \(d_1d_2^*\) in each state. All cells and states are independent.

Each noise-only and injected ensemble has 40,000 independent trials. Each trial fits two unrestricted real powers at fixed bin, sky basis, baseline states and spectral shape. There are no sky scans, cuts, empirical weights or detection thresholds. A singular value is retained if it exceeds \(10^{-10}\) of the largest singular value of the whitened design. The noise-only quadrature covariance \(V=I/(2L)\) sets the weights in both ensembles.

## Cross-power moments and a map uncertainty check

Write \(z=d_1d_2^*\) for one product. Proper-complex Gaussian pairings give \(E|z-c|^2=a^2\) and \(E[(z-c)^2]=c^2\). The second quantity is a pseudo-covariance and can be nonzero even though the underlying detector coefficients are proper. For the average of \(L\) products in one state, the quadrature covariance is

\[
 V_j^*=\frac{1}{2L}\begin{pmatrix}
 a^2+\operatorname{Re}(c_j^2) & \operatorname{Im}(c_j^2)\\
 \operatorname{Im}(c_j^2) & a^2-\operatorname{Re}(c_j^2)
 \end{pmatrix}.
\]

The normal equations use real and imaginary parts of the complex response just once per state. For real data vector \(y\) and design \(A\), the weights producing the dirty and clean maps are \(D=A^TV^{-1}\) and \(B=F^+D\), where \(F=DA\). Under matching noise moments \(\mathrm{Cov}(Dy)=F\). The injection keeps the fit weights at their null value, so the exact covariances are \(DV_*D^T\) and \(BV_*B^T\). For this two-state design \(F=128I\). The table gives Monte Carlo standard errors of each trial mean or centered second-moment estimate; covariance contributions are centered on the known ensemble mean.

| Ensemble and quantity | Prediction | Measured ± MC SE |
|---|---:|---:|
| Noise, first clean pixel variance | 0.0078125 | 0.0079254 ± 0.0000575 |
| Noise, first dirty pixel variance | 128 | 129.85 ± 0.94 |
| Injected, first clean pixel variance | 0.0114625 | 0.0115097 ± 0.0000819 |
| Injected, second clean pixel variance | 0.0114625 | 0.0113822 ± 0.0000815 |
| Injected, covariance of clean pixels | 0.0001000 | 0.0001334 ± 0.0000585 |
| Injected, first dirty pixel mean | 20.48 | 20.500 ± 0.069 |

The first state contributes only the pixel sum; the imaginary quadrature of the second measures their difference. Copying one pixel column into an environmental template produces an exact null direction (1, 0, −1) in the augmented mean model. This grouping leaves the origin of that cross spectrum unidentified. The code checks the rank and equal predicted means. It makes no claim to separate realistic magnetic noise with independent witness information.

## Reproduction

Run `.venv/bin/python validation/numerical/VAL-SGWB-MAP-001.py` from the repository root. Supply `--output` and an alternate path to keep both records. The adjacent JSON configuration fixes the model and PCG64 seed 2026121103 with separate noise and injection streams. The result records every component, its Monte Carlo error, the environment and code hashes. Twelve grouped checks passed. These include diagonal and off-diagonal second moments, and an independent direct normal-equation solve using three measurements, two parameters and a non-diagonal quadrature covariance. Its dirty-map weights, Fisher matrix and clean-map weights agreed with the whitened SVD implementation within \(4.5\times10^{-16}\). All sampled moments were within 1.97 estimated standard errors of their predictions (acceptance limit 5). The ensemble contains synthetic detector coefficients. [Source formulation](https://arxiv.org/abs/1608.06889v2)

Portable evidence files: [Study configuration and conditioning](VAL-SGWB-MAP-001.json) · [Measurements, uncertainty and software environment](VAL-SGWB-MAP-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
