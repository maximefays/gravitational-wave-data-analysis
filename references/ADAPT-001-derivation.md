# ADAPT-001 · A rank-one coherent gain with estimated complex covariance

## Design and controls

Take one fixed interior frequency bin, a predetermined nonzero response column \(f\) for \(p\) detectors, and an unrestricted complex signal amplitude \(h\). Under the null each column has known zero mean, proper complex Gaussian noise and common positive-definite covariance \(C=E[xx^\dagger]\). Independent columns represent repeated noise realizations. No scan, centering, amplitude prior, regularization or template selection enters this derivation. For physical Fourier coefficients \(x\) in strain s, \(C=S/(2\Delta f)\) has units (strain s)². With a fixed positive-definite weight covariance \(V\), minimizing the weighted squared residual over \(h\) reduces it by the dimensionless amount

\[
 T(x,V)=\frac{|f^\dagger V^{-1}x|^2}{f^\dagger V^{-1}f}.
\]

The Cireddu control uses \(V=C\). The normalized complex filter output then has unit variance and uniform phase, giving \(T\sim\mathrm{Exp}(1)\) and threshold \(t_\alpha=-\log\alpha\) at single-trial false-alarm probability \(\alpha\). The fixed example \(C_{11}=C_{22}=1,\ C_{12}=+i/2,\ f=(1,1)^T,\ x=(1,i)^T\) gives \(T=3\). Transposing \(C\) changes the result to \(1/3\). [Cireddu convention and phase check](VAL-CIREDDU-001.md)

For the matched-subspace control with \(p>1\), write \(C=\sigma^2 C_0\) with known shape \(C_0\). In those whitened coordinates, let \(E=T(x,C_0)\) and \(R=x^\dagger C_0^{-1}x-E\). Under the null the two orthogonal projections give independent \(E/\sigma^2\sim\mathrm{Gamma}(1,1)\) and \(R/\sigma^2\sim\mathrm{Gamma}(p-1,1)\), with unit scale. Profiling the common scalar scale gives a monotone function of \(F=(p-1)E/R\sim F_{2,2(p-1)}\). In two detectors its 1% upper threshold is 99. A fitted matrix shape changes the distribution again. [Matched-subspace derivation, no interference specialization](REVIEW-SUBSPACE-001.md)

## Independent off-source covariance

Use \(K\ge p\) independent zero-mean training columns, disjoint from the scored column, and their uncentered sample covariance \(\widehat C=W/K\), where \(W=\sum_j y_j y_j^\dagger\). Replacing \((x,V,f)\) by \((Ax,AVA^\dagger,Af)\) with nonsingular \(A\) leaves \(T\) invariant. Thus whiten by the true \(C\) for the calculation and rotate and rescale the response to \(e_1\). This change of coordinates proves that the following unconditional null law applies to a complex Hermitian cross spectrum, including its nonzero imaginary part.

In these coordinates split the \(p\times K\) training matrix into its first row \(a\) and remaining rows \(D\), and the scored column into \((u,v^T)^T\). For \(p>1\) put \(b=(DD^\dagger)^{-1}Da^\dagger\) and \(P=D^\dagger(DD^\dagger)^{-1}D\). The first row of the block inverse of \(W\) is \((1,-b^\dagger)/G\), with Schur complement \(G=a(I-P)a^\dagger\). Hence

\[
 T_{\rm off}=K\,|u-b^\dagger v|^2/G.
\]

Given \(D\), the fit \(b\) and the residual of \(a\) come from independent orthogonal complex Gaussian projections. The residual energy \(G\sim\mathrm{Gamma}(m,1)\) has \(m=K-p+1\) complex dimensions. Its law is independent of \(D\), so \(G\) is independent of \((D,b)\). Given the training set, \(u-b^\dagger v\) is proper complex Gaussian with variance \(1+\|b\|^2\). Write \(J=|u-b^\dagger v|^2/(1+\|b\|^2)\sim\mathrm{Exp}(1)\), independent of the training set.

To obtain the random variance multiplier, conditional on \(D\) one can write \(b=(DD^\dagger)^{-1/2}g\), with \(g\sim\mathcal{CN}(0,I_{p-1})\) independent of \(D\). Rotate its direction onto the first axis using left-unitary invariance of \(D\). The inverse of the resulting first diagonal entry of \((DD^\dagger)^{-1}\) is the Schur-complement energy of one row after fitting \(p-2\) other rows, hence \(\mathrm{Gamma}(K-p+2,1)\). This variate is independent of the length \(\|g\|^2\sim\mathrm{Gamma}(p-1,1)\). Consequently \(\|b\|^2\) is distributed as the latter length divided by that Schur-complement energy, and \(B=(1+\|b\|^2)^{-1}\sim\mathrm{Beta}(m+1,p-1)\). For \(p=1\) take \(B=1\).

The score therefore has the law of \(KJ/(BG)\) with independent factors. Averaging the exponential tail first over \(G\) yields

\[
 \Pr(T_{\rm off}>t)=E_B[(1+tB/K)^{-m}], \qquad t\ge0.
\]

For \(p=2\) this is \(K\int_0^1 b^{K-1}(1+tb/K)^{-(K-1)}\,db\). For \(p=1\) it reduces to the independent scalar-variance result \((1+t/K)^{-K}\). The finite-training tail exceeds \(e^{-t}\) for \(t>0\), since \(B\le 1,\ m\le K\) and \(K\log(1+t/K)<t\). A threshold calibrated by the mixture averages over new training sets and scored vectors. If one realized training set is held fixed across trials, the conditional tail in whitened coordinates is \(\exp(-tBG/K)\).

## Including the scored column in the covariance

Form the uncentered covariance from exactly \(K\) columns, comprising the scored vector at a predetermined label \(j\) and \(K-1\) independent noise columns. Use that covariance in the same gain formula. In the block decomposition above, \(u=a_j\) and \(v=D_{:j}\), so \(u-b^\dagger v=r_j\), the \(j\)th entry of \(r=a(I-P)\), and \(G=\|r\|^2\). Thus

\[
 T_{\rm in}=K\frac{|r_j|^2}{\|r\|^2}.
\]

For every fixed \(K\times K\) unitary \(U\), the rows \((aU,DU)\) have the same joint law as \((a,D)\), and their regression residual is \(rU\). Since \(K\ge p\), \(r\ne0\) almost surely. Its normalized direction is uniform on the complex unit sphere in \(K\) dimensions after averaging over \(D\). It has the direction of \(K\) independent standard complex normal coordinates. Each squared coordinate fraction therefore has the law of one unit exponential divided by itself plus \(K-1\) independent unit exponentials. For \(K>1\),

\[
 T_{\rm in}/K\sim\mathrm{Beta}(1,K-1),\qquad
 \Pr(T_{\rm in}>t)=\big[\max(0,1-t/K)\big]^{K-1}\ (t\ge0),\qquad
 t_{\alpha,\rm in}=K(1-\alpha^{1/(K-1)}).
\]

The bound \(T_{\rm in}\le K\) applies even at \(K=p\). At \(K=p=1\) the score is identically one. For \(K<p\) the unregularized covariance is singular for both designs. Within one set the \(K\) inclusive scores sum to \(K\) exactly, so treating separately scored columns from that set as independent binomial trials gives an incorrect uncertainty model.

This design estimates the unrestricted covariance once under the zero-mean model and uses the resulting weights to fit the amplitude. Re-estimating the covariance after fitting each candidate mean would define a different statistic. For example, when the other \(K-1\) columns alone have invertible scatter \(W_-\), maximizing their joint Gaussian likelihood together with the scored observation under each mean gives a likelihood ratio \([(1+q)/(1+q-d)]^K\), where \(q=x^\dagger W_-^{-1}x\) and \(d=T(x,W_-)\). This follows by applying the determinant lemma to \(W_-+(x-fh)(x-fh)^\dagger\) and minimizing over \(h\).

## Consequences at a fixed false-alarm level

For two detectors and \(K=4\), the known-covariance 1% threshold \(\log 100\) gives an off-source null exceedance probability of 0.151660 by the integral above. The inclusive probability is exactly zero because the threshold exceeds four. The respective finite-sample 1% thresholds are 20.429365 and 3.138226. At \(K=16\) the same known-covariance threshold gives probabilities 0.028038 and 0.006149. Both null laws converge to the known-covariance exponential for fixed \(p,t\) as \(K\) grows. These are analytical predictions for one fixed bin and one fixed response. Signal power, a search over responses and a false-alarm rate per observing time each require additional inputs.
