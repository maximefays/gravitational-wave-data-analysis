# Two Gaussian likelihood convention checks

## What the edition comparisons establish

| Work | Editions inspected | Finding |
|---|---|---|
| Jaranowski & Królak | March 2012 journal revision, §3.2 p. 16 and §5 p. 33; arXiv v2, pp. 13 and 30 | Both define detector columns in Eq. (128) and use the same second-index conjugation in Eq. (132). The Eq. (131) contraction in both editions differs from the metric implied by this covariance for complex cross spectra. |
| Cornish & Romano | Physical Review D 87, p. 122003-4; APS/CHORUS accepted manuscript DE11293, manuscript pp. 3–4; arXiv v2, pp. 3–4 | All three use \(2N\) in the power of \(2\pi\) under the square root in Eq. (28) and \(N\) in Eq. (32). The model still observes both detector streams after the shared signal is marginalized. |

On the final PRD page, Eq. (29) and the accompanying sentence identify the wavelet count. Eq. (33) retains both detector indices in the marginal covariance. The independent derivations below use the arXiv notation. This review concerns the displayed equations in the identified editions. [Living Reviews journal, p. 33](https://link.springer.com/content/pdf/10.12942/lrr-2012-4.pdf#page=33) · [PRD journal, p. 122003-4](https://journals.aps.org/prd/pdf/10.1103/PhysRevD.87.122003#page=4) · [APS accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevD.87.122003)

VAL-COV-001 independently integrates a four-dimensional marginal and evaluates a bilinear network metric by undoing a known detector mixing. The two candidate normalizers give total mass \(1\) and \(2\pi\) for two pixels per detector. The consistent complex cross term gives \(-3\) and the Eq. (131) ordering gives \(+1\) on identical inputs. Both give \(-1\) in the real-spectrum control. These are checks on the displayed densities and metrics at fixed inputs.

## Cornish & Romano, arXiv:1305.2934v2, Eq. (32)

The wavelet example uses \(N\) real coefficients **per detector**. Eq. (28) counts \(2N\) real observations across the two detectors. Integrating out a common random signal changes their covariance to \(C\) in Eq. (33). Both detector streams are still observed. The general convolution identity in Eqs. (25)–(27) likewise retains the dimension of the observed vector.

The Gaussian integral in \(2N\) real dimensions is \((2\pi)^N\sqrt{\det C}\). Accordingly, the normalized density has denominator \(\sqrt{(2\pi)^{2N}\det C}\). Eq. (32) prints \(\sqrt{(2\pi)^N\det C}\). For one pixel and unit independent detector noise, the limit of vanishing signal variance gives \(C=I_2\). The printed density then integrates to \(\sqrt{2\pi}\). A convention counting all detector coefficients in \(N\) would normalize Eq. (32) in isolation, but would change the meaning of \(N\) between Eqs. (28) and (32). The multiplicative discrepancy cancels in a likelihood ratio when both densities carry the same factor. The \(h\) still shown on the left of Eq. (32) has been integrated out on the right. The remaining signal parameters specify its prior variance.

Source checked in the local v2 PDF, pp. 3–4, Eqs. (25)–(33), and HTML anchors \(\texttt{S0.E28}\), \(\texttt{S0.E32}\), and \(\texttt{S0.E33}\).

## Jaranowski & Królak, arXiv:0711.1115v2, Eqs. (131)–(132)

Eq. (128) defines column vectors. At positive frequency, Eq. (132) defines \(S_n\) by the ordering \(\mathbb E[\tilde n_I(f)\tilde n_J^*(f')]=\tfrac12\delta(f-f')S_{n,IJ}(f)\). For positive-definite Hermitian \(S_n\), whitening these columns with \(S_n^{-1/2}\) gives the integrand \(4\operatorname{Re}(\tilde x^\dagger S_n^{-1}\tilde y)\) in Eq. (130)'s likelihood metric. To place the conjugate on \(\tilde y\), the equivalent expression is \(4\operatorname{Re}(\tilde x^T(S_n^{-1})^*\tilde y^*)\). Eq. (131) prints the latter ordering with the unconjugated inverse. This corresponds to defining the cross spectrum with the conjugate on the first detector index. Either convention can be used consistently. Real symmetric cross spectra, including diagonal spectra, give identical metrics in both orderings.

For one positive-frequency bin take
\[
 S_n=\begin{pmatrix}1&i/2\\-i/2&1\end{pmatrix},\qquad \tilde x=\tilde y=(1,i)^T .
\]
The eigenvalues along \(\tilde x\) and \(\tilde x^*\) are \(1/2\) and \(3/2\), respectively. Before the common \(4\,df\) factor, whitening under Eq. (132) gives \(4\), whereas direct use of Eq. (131) gives \(4/3\). Both results are real. Taking the real part cannot resolve this difference. The example uses only \(f>0\), so interpretation of the one-sided notation at negative frequencies does not affect it.

Source checked in the local v2 PDF, Sec. 5, p. 30, Eqs. (127)–(132), and HTML anchors \(\texttt{S5.E131}\) and \(\texttt{S5.E132}\). I derived both checks from the v2 source documents without consulting project extractions, implementations, or prior reviews of these papers. These are reviewer observations about the cited versions.
