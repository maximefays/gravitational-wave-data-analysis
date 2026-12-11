# Candidate index error in the variance of null energy minus incoherent energy

**Scope.** PAPER-CHATTERJI-2006, Eq. (44), arXiv:gr-qc/0605002v2 p. 8 and Physical Review D 74, 082005-9. The source TeX and both rendered PDF pages have been checked. This is an independently found conflict with the displayed equation. Author confirmation and an authoritative correction remain open. [Preprint](https://arxiv.org/abs/gr-qc/0605002v2) · [Version of record](https://doi.org/10.1103/PhysRevD.74.082005)

**Calculation.** In one independent proper complex bin take \(B=Q-\mathrm{diag}(Q_{aa})\), \(x=\mu+z,\ z\sim\mathcal{CN}(0,I)\). For real symmetric \(B\), the noncentral part of \(\mathrm{Var}(x^HBx)\) is
\[
 2\sum_\alpha |(B\mu)_\alpha|^2 =
 2\sum_{\alpha\beta\gamma} B_{\alpha\beta}B_{\alpha\gamma}\mu_\beta^*\mu_\gamma.
\]
Eq. (44) substitutes \(\rho^2_{\alpha\gamma}\) where the expansion gives \(\rho^2_{\beta\gamma}\), with \(\rho^2_{uv}=\sum_k\mu_{u,k}^*\mu_{v,k}\) defined in Eq. (35). The central trace term agrees. The argument conditions on deterministic transient means and inherits the paper's frequency-independent real \(Q\) for the compressed \(\rho\) notation.

**Minimal counterexample.** Use two aligned sites with null projector \(Q=\frac12\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\), a single-site transient \(\mu=(3,0)^T\), and one bin. Every printed signal term vanishes because \(\alpha\ne\gamma\) on the support of \(B_{\alpha\gamma}\). Independently, \(\Delta=-\mathrm{Re}(x_1^*x_2)\); its central contribution has variance \(1/2\), and \(-3\,\mathrm{Re}(z_2)\) adds \(9/2\). The covariance of the linear and quadratic contributions is zero by vanishing odd Gaussian moments. The total is 5.

**Evidence.** VAL-NET-001 measures \(5.0386\) with batch Monte Carlo standard error \(0.0345\). A separate reviewer examined the contraction with an in-span transient and a three-detector rank-two response, obtaining 10/9 from the independent derivation and −2/9 from the printed expression; see REVIEW-CHATTERJI-44. The discrepancy does not change the definitions of either observed energy, and does not by itself invalidate the paper's simulation outputs. No consequences for empirical detector veto performance were measured here.
