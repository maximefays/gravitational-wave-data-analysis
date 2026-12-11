# ADAPT-002 · Two scored vectors sharing one covariance estimate

## Experiment and fixed-covariance controls

A trial comprises two predetermined detector vectors at the same fixed frequency and response, drawn independently from the zero-mean proper complex normal law with the same positive-definite coefficient covariance \(C=E[xx^\dagger]\). Report one exceedance when the larger of their two scores exceeds \(t\). The response \(f\in\mathbb C^2\) is fixed and nonzero. Each cell fits its own unrestricted complex amplitude. The estimated covariance \(V=W/K\) uses the **uncentered** scatter \(W=YY^\dagger\) of exactly \(K\) columns, once per trial. In the off-source design the scored pair is independent of \(Y\). In the inclusive design the pair occupies two predetermined columns. By exchangeability we label these columns 1 and 2. \(K\ge2\) ensures invertibility almost surely. The search has exactly two cells and no additional maximization over time, frequency, sky or response.

The dimensionless reduction of the weighted residual for one cell is
\[
 T(x,V)=\frac{|f^\dagger V^{-1}x|^2}{f^\dagger V^{-1}f}.
\]
In the physical Fourier convention \(x\) has units strain s and \(C=S/(2\Delta f)\) has units (strain s)². A simultaneous nonsingular change of detector coordinates \(x\mapsto Ax,\ f\mapsto Af,\ V\mapsto AVA^\dagger\) preserves the score. This allows true whitening and rotation of the response to the first axis for the derivation. It leaves the calibration valid for \(C_{12}=+i/2\) in normalized coefficient units. A fixed-data check is needed to verify the implementation's orientation. For \(C_{11}=C_{22}=1,\ f=(1,1)^T,\ x=(1,i)^T\), the gains are 3 using \(C\) and \(1/3\) using \(C^T\). [Phase-sensitive Cireddu control](VAL-CIREDDU-001.md)

With \(V=C\), both gains are independent unit exponentials. With known shape and unknown scalar variance fitted within each cell, the two-detector matched-subspace ratio (one complex signal dimension, one residual, no interference) is the ratio of two independent unit exponentials in each cell. Its survival is \(1/(1+t)\) under the null. The two cells remain independent for this ratio. At per-pair significance \(\alpha\), either control needs a marginal upper tail \(u=1-\sqrt{1-\alpha}\). At \(\alpha=0.01\), the known-covariance gain cut \(t_0=-\log u\) is 5.29580794 and the fitted-scalar ratio cut \(1/u-1\) is 198.49874371. [Matched-subspace control](REVIEW-SUBSPACE-001.md)

## Two off-source scores

In whitened and rotated coordinates write the two training rows as \(a,d\in\mathbb C^{1\times K}\), each containing independent standard complex normals. Write \(s=dd^\dagger\), \(P=d^\dagger d/s\), \(c=ad^\dagger/s\) and \(G=a(I-P)a^\dagger\). The Schur complement of \(s\) in \(W\) is \(G\). The first row of \(W^{-1}\) is \((1,-c)/G\). For scored columns \(x_j=(u_j,v_j)^T\) this gives
\[
 T_j=K|u_j-cv_j|^2/G.
\]
Given the training rows, the two linear forms are independent complex normals of variance \(1+|c|^2\). Thus each conditional upper tail is \(q=\exp[-t B G/K]\), where \(B=1/(1+|c|^2)\). The pair tail given the fit is \(2q-q^2\).

Conditional on \(d\), the regression coefficient \(c\sqrt{s}\) is a standard complex normal independent of the residual energy \(G\sim\mathrm{Gamma}(K-1,1)\) (unit scale), by orthogonal projection. Both conditional laws are constant in \(d\). Consequently \(s\sim\mathrm{Gamma}(K,1)\), \(s|c|^2\sim\mathrm{Gamma}(1,1)\) and \(G\) are independent. Changing variables from these first two gamma variables to their sum and fractional share gives \(B=s/(s+s|c|^2)\sim\mathrm{Beta}(K,1)\). Averaging \(q\) over \(G\), then \(B\), recovers the one-cell survival
\[
 H_K(t)=K\int_0^1 b^{K-1}(1+tb/K)^{-(K-1)}\,db .
\]
The same training set supplies \(B,G\) to both cells. Averaging the conditional pair tail therefore yields
\[
 \Pr(\max_j T_j>t)=2H_K(t)-H_K(2t),\qquad t\ge0 .
\]
The marginal-independence calculation \(2H_K(t)-H_K(t)^2\) overstates the pair probability by exactly \(\mathrm{Var}(q)\). A small realized rate \(BG/K\) raises the exceedance probability for both cells. Although the fitted threshold restores the target averaged over fresh fits, its conditional false-alarm probability for an individual fit is still \(2q-q^2\). [One-cell finite-training analysis](ADAPT-001-derivation.md)

## Two columns included in their own covariance

For this case use detector coordinates directly. Define \(H=W^{-1/2}Y\), whose two rows are orthonormal, and \(v=W^{-1/2}f/\|W^{-1/2}f\|\). The same score, now applied to column \(j\) of \(Y\), becomes
\[
 T_j=K|(v^\dagger H)_j|^2 .
\]
The Gaussian training matrix has the same density under \(Y\mapsto YU\) for any fixed \(K\times K\) unitary \(U\), since its density depends on \(Y\) through \(YY^\dagger\). This transformation fixes \(W,v\) and sends \(v^\dagger H\mapsto v^\dagger HU\). Conditional on \(W\), that row has norm one and rotationally invariant distribution. It therefore has the law of \(K\) independent standard complex normals normalized by their common Euclidean length. The fractions \(T_j/K\) are unit exponentials divided by their sum. Changing variables to sum and fractions gives constant density on the simplex (Dirichlet with all parameters one).

For \(m=1,2\), requiring each of \(m\) specified fractions to exceed \(t/K\) translates the simplex and scales its \(K-1\) free dimensions by \(1-mt/K\), whenever that factor is positive. Write \(J_K(t)=(1-t/K)_+^{K-1}\), using the positive part. Inclusion–exclusion gives
\[
 \Pr(\max_{j=1,2}T_j>t\mid W)=2J_K(t)-J_K(2t),\qquad t\ge0 .
\]
This law also holds marginally. The two inclusive scores compete for a total of \(K\) across the entire training set. For \(0<t<K\), the independent-marginal approximation understates the pair probability by \(J_K(t)^2-J_K(2t)>0\). At or above \(K/2\) joint exceedances are impossible. At or above \(K\) even one exceedance is impossible. Holding the complete training matrix fixed would fix both inclusive scores. Conditioning only on its scatter retains the stated Dirichlet randomness.

## Finite-training predictions

The table uses deterministic quadrature of \(H_K\) on \([0,1]\) and scalar root finding for each 1% pair cut. Probabilities are per independent pair of scored noise vectors with a fresh covariance fit. The last two columns instead apply each design's correct one-cell law at marginal tail \(u=1-\sqrt{0.99}\), as though the two cells had independent scores, then evaluate the resulting **actual** pair probability.

| \(K\) | Off-source at \(t_0\) | Inclusive at \(t_0\) | Off-source 1% cut | Inclusive 1% cut | Off-source at independence cut | Inclusive at independence cut |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 31.50653% | 0% | 58.540081 | 2.787868 | 0.861793% | 1.002513% |
| 8 | 7.82005% | 0.100847% | 10.501409 | 4.247062 | 0.974402% | 1.002513% |
| 32 | 1.98331% | 0.733017% | 6.159559 | 5.026648 | 0.996959% | 1.001672% |
| 128 | 1.20427% | 0.932624% | 5.493187 | 5.228254 | 0.999402% | 1.000517% |

For fixed \(t\) as \(K\to\infty\), \(B\to1\), \(G/K\to1\) in probability and \(J_K(t)\to e^{-t}\), recovering the known-covariance two-cell result \(2e^{-t}-e^{-2t}\). The finite-training laws assume iid columns, proper complex Gaussian noise with known zero mean, a common true covariance, equal weighting and a predetermined response. Centering, correlated scored columns, refitting a covariance around each fitted signal, regularization and selecting additional search cells would each change the experiment. The derivation addresses noise-only probability per pair. A false-alarm rate per observing time would also require a timing and trigger-counting model.
