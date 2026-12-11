# VAL-COV-001 · Counting Gaussian observations and orienting a network inner product

Two deterministic checks resolve the formulas under stated data conventions. The first integrates a real marginal density over the observations that remain after removing a latent signal. The second keeps the data and detector ordering fixed and changes which coefficient is conjugated. The numerical results identify which expressions follow from each convention. Edition-specific locators and transcription evidence belong to REVIEW-GAUSSIAN-CONVENTIONS.

## Two detectors, two wavelet pixels per detector

At each of \(N=2\) independent pixels, let \(d_1=h+n_1,\ d_2=h+n_2\). The three variables on the right, \(h,n_1,n_2\), are independent zero-mean real normals with variances \(v,a,a\). Integrating out \(h\) leaves two observed real coefficients per pixel. In the orthonormal sum and difference channels their variances are \(a+2v\) and \(a\). This gives an independent way to integrate the joint kernel with unit coordinate Jacobian. In \(2N\) dimensions its integral is \((2\pi)^N\sqrt{\det C}\). Here \(C\) is the marginal covariance of the full observed vector.

The experiment used \(a=v=1\) in common squared coefficient units, and computed the four-dimensional integral as a product of one-dimensional quadratures. The denominator for each candidate was evaluated separately from the full covariance determinant. Repeating the calculation at \(v=0\) gives the product of independent detector noise densities as a control.

| Denominator of the candidate density | Integrated mass with shared signal | Integrated mass with zero signal |
|---|---:|---:|
| \(\sqrt{(2\pi)^{2N}\det C}\) | 1.000000 | 1.000000 |
| \(\sqrt{(2\pi)^N\det C}\) | 6.283185 | 6.283185 |

The second mass is \((2\pi)^{N/2}\) in general. It follows from using the per-detector count as the observation dimension. A symbol defined as the *total* count would give a consistent expression with a single power of that symbol in the exponent. The factor here is independent of \(C\) and the data. It cancels in a likelihood ratio if both hypotheses carry the same factor. An absolute density or a ratio with only one affected hypothesis retains it. The largest estimated relative quadrature error from the one-dimensional integrals was \(1.5\times10^{-12}\) after propagation. [Cornish & Romano, wavelet model and marginalization, v2](https://arxiv.org/pdf/1305.2934v2)

## A bilinear product with a complex cross spectrum

Consider one interior positive-frequency bin with \(\Delta f=1/4\,\mathrm{Hz}\). Independent latent noise channels \(u,v\) have unit one-sided spectra in the chosen strain units. Detector 1 sees \(u\) and detector 2 sees \(ku+v\), where \(k=1+i\). For the second-index conjugation \(S_{ab}\propto E[n_a n_b^*]\), the resulting one-sided spectrum is

\[
 S=\begin{pmatrix}1&1-i\\1+i&3\end{pmatrix}.
\]

The eigenvalues \(2\pm\sqrt{3}\) ensure positive definiteness. Take two *distinct* Fourier columns \(x=(1,0)^T,\ y=(0,1+2i)^T\) in strain seconds. Undoing the physical mixing maps a column \(z\) to \((z_1,z_2-kz_1)^T\). The ordinary Euclidean product in these latent channels gives the reference \(4\Delta f\,\mathrm{Re}[(-1+i)(1+2i)]=-3\). A mixed inner product can be negative even though all self-products are nonnegative.

| Computation, including \(4\Delta f\) and real part | \(k=1+i\) | \(k=1\) control |
|---|---:|---:|
| Undo the detector mixing, then take the product | −3 | −1 |
| \(x^\dagger S^{-1}y\) | −3 | −1 |
| \(x^T S^{-1}y^*\) | +1 | −1 |
| \(x^T (S^T)^{-1}y^*\) | −3 | −1 |

In the last row \(S^T\) is the first-index-conjugated spectrum. Conjugating the entire scalar \(x^\dagger S^{-1}y\) preserves its real part and conjugates the inverse as well. The control retains correlated noise, both data columns and their phases, and only removes the imaginary part of the detector coupling. Its real symmetric spectrum conceals the ordering error. The common positive-frequency scaling makes each entry dimensionless. [Jaranowski & Królak, v2, Sec. 5](https://arxiv.org/pdf/0711.1115v2)

These checks use known variances and a fixed spectral matrix. All results are deterministic with an absolute comparison tolerance of \(10^{-10}\). They do not measure an effect on an actual search, a posterior, or a pipeline using estimated spectra.

Portable evidence files: [Real marginal and complex cross-spectrum fixtures](VAL-COV-001.json) · [Marginal normalization and cross-spectrum results](VAL-COV-001-results.json).

**Reproduction scope.** The portable evidence files document the reported study. Run the instructions from the development checkout for the original environment, study driver and any external inputs. [Bundled artifacts](experiments.md)
