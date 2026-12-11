# Independent mathematical review of Chatterji et al., Eq. (44)

The signal-dependent term in Eq. (44) requires \(\rho^2_{\beta\gamma}\) where both editions print \(\rho^2_{\alpha\gamma}\). The noise-only term is correct under the independent complex-bin convention used for the paper's moments.

## Derivation

Fix the trial direction, the frequency bins, the whitening and the transient. The average is over stationary detector noise. With equal noise spectra, the paper's time-aligned representation gives a frequency-independent real symmetric projector \(Q=A^TA\). Set \(B=Q-\operatorname{diag}(Q)\), where the second term is the diagonal matrix with entries \(Q_{\alpha\alpha}\). In one bin the dimensionless energy difference is \(X=(n+g)^\dagger B(n+g)\). Use a centered proper complex Gaussian \(n\) with \(\mathbb E[nn^\dagger]=I\), \(\mathbb E[nn^T]=0\), and independent real and imaginary quadratures of variance \(1/2\).

Diagonalize \(B\) with eigenvalues \(\lambda_i\). In its eigenbasis \(X=\sum_i\lambda_i|z_i+h_i|^2\), with independent unit complex normals \(z_i\) and transformed signal \(h\). For each summand, \(|z_i|^2\) has variance 1, \(2\operatorname{Re}(z_i^*h_i)\) has variance \(2|h_i|^2\), and their covariance vanishes by sign symmetry. Hence independent bins give

\[
\operatorname{Var}(E_{\rm null}-E_{\rm inc})
= K\operatorname{tr}(B^2)+2\sum_{k=1}^K\|Bg_k\|^2 .
\]

In Eq. (35) the star is on the **first** detector, so \(\rho^2_{\beta\gamma}=\sum_k g_{\beta k}^*g_{\gamma k}\). Expanding the norm gives \(2\sum_{\alpha\beta\gamma}B_{\alpha\beta}^*B_{\alpha\gamma}\rho^2_{\beta\gamma}\). The index \(\alpha\) denotes the common output row of both matrix factors. The paper's \(B\) is real, so the first conjugate has no effect. Interchanging \(\beta,\gamma\) pairs complex conjugates and the sum is real. The trace equals \(\sum_{\alpha\ne\beta}|Q_{\alpha\beta}|^2\).

## One-bin coherent counterexample

Take three equally whitened detectors with a response plane spanned by \((1,-1,0)^T\) and \((1,1,-2)^T\). The orthogonal null projector is \(Q=\mathbf1\mathbf1^T/3\), with \(\mathbf1=(1,1,1)^T\). A unit amplitude in the first polarization gives \(g=(1,-1,0)^T\) and \(Qg=0\) at the true direction. This is an algebraic network example. Here \(B\) has zero diagonal, all off-diagonals equal \(1/3\), and \(Bg=-g/3\). The noise term is \(6/9\) and the signal term is \(4/9\), giving variance **\(10/9\)**. In the printed expression each row sum of \(B\) is \(2/3\), so its signal term is \(2(2/3)g^TBg=-8/9\). Its total **\(-2/9\)** is impossible for a variance.

## Scope and source checks

- Eq. (33) allows a general detector transient. Eq. (34) gives a GW as an example. The linearly polarized illustration in Eqs. (37)–(38) supplies no restriction on Eqs. (39)–(44). The coherent example above also satisfies the stronger true-direction condition. The derivation is conditional on the transient, including when it represents a glitch. A stochastic glitch population or a sky direction chosen by minimizing over the data requires further averaging or selection analysis.
- Eq. (23) specifies conjugated covariance. The \(2E_{\rm null}\) chi-square law following Eq. (24) uses two real degrees of freedom per complex bin. Use one member of each conjugate pair for real strain, excluding DC and Nyquist, and compute Eq. (35) on those same \(K\) bins. The paper explicitly uses 60 positive-frequency bins in its example. In the formal full DFT of a real record the conjugate bin duplicates its partner's quadratic energy, doubling that energy and quadrupling its variance. Any included real endpoint has its own one-quadrature variance. Eq. (23) alone does not establish properness or independence of both members.
- Checked the definitions and assumptions in Eqs. (21)–(24), (27)–(30) and (33)–(38), the printed contraction in Eq. (44), and the accompanying positive-frequency prescription. Eq. (44) is in Sec. II D on journal page 082005-9 (PRD 74, 082005) and on page 8 of arXiv:gr-qc/0605002v2. I read the two local PDFs and the supplied manuscript TeX, including a visual check of the typeset journal indices. I derived the result without reading project extractions, implementations, or prior validation results. This review checks the formula analytically and does not replicate the paper's simulations.

The [public literature follow-up](REVIEW-044-literature.md) documents the edition, forward-citation and correction searches and obtains the same variance from an independently published transform for indefinite complex quadratic forms.
