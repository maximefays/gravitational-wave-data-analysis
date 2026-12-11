# VAL-CIREDDU-001 · A complex cross spectrum in the network likelihood

Cireddu et al. conjugate the **second** detector's Fourier coefficient in Eq. (6a). At equal frequencies the paper's one-sided spectral matrix is therefore \(S_k=2\Delta f\,E[X_k X_k^\dagger]\), with \(X_k\) a column of physical Fourier coefficients. NET-PROJ-001 takes the coefficient covariance \(C_k=S_k/(2\Delta f)\). A spectral estimate formed as \(E[X_\ell^*X_m]\) requires a transpose before this conversion. The sign of an imaginary cross spectrum distinguishes the two conventions. [Cireddu et al., arXiv v3, Sec. II.A, pp. 2–3, Eqs. (6)–(9)](https://arxiv.org/pdf/2312.14614v3)

## Independent derivation

Take one fixed interior bin of a real strain record and \(D\) detectors. In the project convention the physical DFT has units strain s, \(S_k\) has units strain²/Hz, and \(C_k\) has units (strain s)². Assume known positive-definite \(C_k=LL^\dagger\), deterministic mean \(s_k\), and proper complex Gaussian noise. With \(r_k=d_k-s_k=Lz_k\), the \(2D\) real quadratures of \(z_k\) are independent normals of variance \(1/2\). The real Jacobian of the complex map \(L\) is \(|\det L|^2=\det C_k\). Thus the density with respect to the real and imaginary parts of the measured Fourier coefficients is

\[
 p_k(d_k\mid s_k,C_k)=\frac{e^{-q_k}}{\det(\pi C_k)},\qquad
 q_k=\|L^{-1}r_k\|^2=2\Delta f\,r_k^\dagger S_k^{-1}r_k .
\]

Multiplying over independent retained bins recovers Eq. (7), with the determinant to the first power. The real network inner product in Eq. (9) gives \((r|r)=2\sum_k q_k\), producing the exponent in Eq. (8). Each \(q_k\) is dimensionless. The determinant cancels when comparing means at the same covariance and must be retained for a normalized density or covariance-dependent inference. For a common complex amplitude \(h\) in one bin and fixed response column \(F\), profiling over \(h\) yields \(\log\Lambda=\|P L^{-1}d\|^2\), where \(P\) projects onto \(\mathrm{col}(L^{-1}F)\).

## A phase-sensitive check with an independent real Gaussian model

Set \(\Delta f=1/4\,\mathrm{Hz}\), \(d=(1,i)^T\) in strain s, and \(F=(1,1)^T\). The known coefficient covariance and one-sided spectrum are

\[
 C=\begin{pmatrix}1&i/2\\-i/2&1\end{pmatrix},\qquad S=2\Delta f\,C .
\]

To specify the same noise in real coordinates, start with independent proper complex \(u,v\) of variance one and take \(n_1=u,\ n_2=-iu/2+\sqrt{3}\,v/2\). In particular \(E[n_1 n_2^*]=+i/2\). The numerical oracle maps four independent real unit normals directly onto the measured quadratures. It evaluates a normalized four-dimensional real normal density and fits the real and imaginary parts of \(h\) by ordinary least squares in the independent coordinates. The complex calculation separately takes the configured \(S\), evaluates the Eq. (7) quadratic and Eq. (9) component sum, and passes \(C\) into the network Cholesky/SVD implementation.

| Quantity | Analytic value | Numerical result |
|---|---:|---:|
| Noise-only quadratic \(q\) | \(4\) | 4.000000 |
| Eq. (8) inner product \((d\mid d)\) | \(8\) | 8.000000 |
| Normalized \(\log p(d\mid 0,C)\) | \(-4-\log(3\pi^2/4)\) | −6.00177769924702 |
| Profile gain \(\log\Lambda\) | \(3\) | 3.000000 |
| Fitted residual energy | \(1\) | 1.000000 |
| Quadratic using \(C^T\) on the same data | \(4/3\) | 1.333333 |
| Profile gain using \(C^T\) on the same data | \(1/3\) | 0.333333 |

Both candidate matrices are Hermitian positive definite and have eigenvalues \(1/2,3/2\). Transposing interchanges the eigenspaces, taking the eigenvalue of \(d\) from \(1/2\) to \(3/2\) while preserving the determinant. Hermiticity, reality of the quadratic and a successful Cholesky factorization all survive this error. For the correct orientation the fitted amplitude is \(3(1+i)/4\), leaving unit residual energy. The real density and the complex likelihood agree within the configured \(10^{-12}\) absolute tolerance.

The test is deterministic. The bin, signal direction, covariance and data are fixed. The only maximization fits the two real amplitude coordinates. There is no sampling uncertainty or trials calibration. The independent-bin reduction is exact in the periodic Gaussian Fourier model and is a Whittle approximation for a general finite stationary record. DC and an even-length Nyquist bin have real Gaussian densities. Taper-induced inter-bin correlations, an estimated spectrum, and measured detector noise require separate evidence.

Portable evidence files: [Complex detector covariance and fixed response](VAL-CIREDDU-001.json) · [Recorded normalization, orientation and projection checks](VAL-CIREDDU-001-results.json).
