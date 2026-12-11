# REVIEW-SUBSPACE-001 · Which matched-subspace detector equals coherent network energy?

Scharf and Friedlander's unrestricted real signal subspace with known covariance gives the same reduction in whitened squared residual as NET-PROJ-001. Their interference model requires fitting a fixed nuisance subspace under both hypotheses. Profiling a common unknown noise scale changes the ranking to a ratio with residual energy in the denominator. This review derives the proper-complex counterpart and checks the distinct one-sided rank-one case against the printed equations. [Scharf & Friedlander, IEEE Transactions on Signal Processing 42 (1994), 2146–2157](https://doi.org/10.1109/78.301849)

## Two nested mean models

In Sec. II, pp. 2146–2147, \(H\) and \(S\) span the paper's signal and interference, and the real Gaussian noise has covariance \(\sigma^2R_0\) with known shape \(R_0\). The source takes the two subspaces to have zero intersection, allows nonorthogonal directions and assumes enough residual dimensions. For a network, write the null mean as \(B\gamma\) and the alternative mean as \(B\gamma+Fh\). Both amplitudes are unrestricted in the field of the data. Fix the sampling design, bases and covariance model before fitting. With \(R_0=LL^\dagger\), whiten all three inputs. Write \(x=L^{-1}d,\ A=L^{-1}F,\ W=L^{-1}B\), where a dagger is the transpose for real data. Work in the units set by \(R_0\), so an energy divided by \(\sigma^2\) is dimensionless. [Published paper, Secs. II–III](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=2)

Let \(P_M\) project orthogonally onto the column space of \(M\), \(Q=I-P_W\), and \(G=QA\). Every column of \(A\) is a sum of its components in \(\mathrm{col}(W)\) and \(\mathrm{col}(G)\). Conversely, subtracting its nuisance projection puts every column of \(G\) in the joint span. These spaces therefore give the orthogonal decomposition \(P_{[W,A]}=P_W+P_G\). The minimized squared residuals under the two hypotheses are

\[
 \operatorname{RSS}_0=\|Qx\|^2,\quad
 R=\operatorname{RSS}_1=\|(Q-P_G)x\|^2,\quad
 E=\operatorname{RSS}_0-\operatorname{RSS}_1=\|P_Gx\|^2 .
\]

This proves the projector identities behind Eqs. (3.6)–(3.8) and (7.2)–(7.3) directly. To use NET-PROJ-001 with a nuisance subspace, choose orthonormal columns \(U\) spanning \(\mathrm{col}(W)^\perp\). Supply \(U^\dagger x,\ U^\dagger A\) and the corresponding \(\sigma^2 I\) in those coordinates for known scale. Working in the complement also avoids attempting to Cholesky-factor the singular covariance \(\sigma^2Q\) in the original coordinates. With \(B\) empty this reduces to the usual network fit. [Published paper, pp. 2148, 2153–2154](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=8)

## Calibration at a fixed design

Let \(n\) be the number of real or complex data coordinates, \(t=\operatorname{rank}(W)\), \(q=\operatorname{rank}(G)\), and \(m=n-t-q\). With mean \(W\gamma+Ah\), the signal surviving the nuisance projection is \(Gh\). Set \(b=1\) for real Gaussian data or \(b=2\) for proper complex Gaussian data with covariance \(\sigma^2I\). Each real quadrature of a unit proper complex coefficient has variance \(1/2\). In an orthonormal basis for the two orthogonal projected spaces, the energy sums are independent with laws

\[
 bE/\sigma^2\sim\chi^2_{bq}(\lambda),\qquad
 bR/\sigma^2\sim\chi^2_{bm},\qquad
 \lambda=b\|Gh\|^2/\sigma^2 .
\]

The null sets \(\lambda=0\). The real case gives the paper's Sec. VII result. With known \(\sigma^2\), \(2\log\Lambda=bE/\sigma^2\). In particular NET-PROJ-001's proper complex signal energy equals \(\log\Lambda\) when the input covariance includes the whole noise scale. A threshold chosen after scanning sky, rank or frequency has a different sampling law. [Published paper, pp. 2153–2154, Eqs. (7.1)–(7.7)](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=8)

For an unknown common scale, maximizing the full \(n\)-coordinate likelihood under each hypothesis gives \(\hat{\sigma}_i^2=\operatorname{RSS}_i/n\). Thus \(\Lambda=(1+E/R)^{bn/2}\). The paper uses the root ratio \(1+E/R\) in Eq. (8.2) and subtracts one in Eq. (8.3). For \(q,m>0\), the calibrated variate \((E/q)/(R/m)\) has an \(F_{bq,bm}(\lambda)\) law. The degrees-of-freedom divisor \(m\) makes \(R/m\) an unbiased full-model scale estimate and is distinct from the maximum-likelihood divisor \(n\). This extension uses Gaussian independence of the fitted and residual projections. With a single vector in dimension at least two, even at a fixed nonzero residual an unrestricted covariance can shrink its eigenvalues orthogonal to that residual toward zero. The Gaussian density then grows without bound. Using training data to estimate such a covariance changes the whitening and the fitted directions. Calibration then depends on the covariance estimator, its training data and their dependence on the measurement. [Published paper, pp. 2154–2155, Eqs. (8.1)–(8.8)](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=9)

The nested-space argument extends to overlapping or redundant bases by using the effective rank \(q=\operatorname{rank}([W,A])-t\). If the entire signal lies in the nuisance space, \(q=0\) and the improvement is identically zero. If \(m=0\), a known-scale energy still exists, but an exact fit leaves zero residual for scale inference and the finite \(F\) comparison is undefined. Deliberately discarding near-null directions changes \(q\) and the tested mean family.

## Known polarity and the printed one-sided power

The positive real amplitude in Sec. V restricts the signal to a ray. Let \(g\) be its nuisance-projected unit direction and \(Z=g^TQx/\sigma\sim N(a,1)\), where \(a\ge 0\) is the projected signal amplitude in noise units. Maximizing over the ray gives \(2\log\Lambda=(\max(0,Z))^2\). Both signs of an unrestricted real amplitude yield \(Z^2\). One unrestricted complex coordinate instead fits two real quadratures. The null in the positive-ray case has mass \(1/2\) at zero and the remaining half is central \(\chi^2_1\). [Published paper, pp. 2150–2151, Eqs. (5.7), (5.15)–(5.21)](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=5)

At a positive squared threshold \(\eta\), the ray test rejects exactly when \(Z>\sqrt{\eta}\), hence its power is \(\Phi(a-\sqrt{\eta})\). The alternative mixture and power in Eqs. (5.12) and (5.14) use the positive-sign probability times an *unconditional* noncentral squared-normal tail. For \(a=1,\eta=1\) that product is \(\Phi(1)[1/2+\Phi(-2)]=0.439813\), while the exact probability is \(1/2\). Sign and squared magnitude are dependent for \(a>0\). The signed-normal form in Eq. (5.17) yields the correct tail at the square-root threshold. [Published paper, pp. 2150–2151](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=5)

With unknown scalar scale, the signed statistic becomes \(Z/\sqrt{V/m}\) for an independent \(V\sim\chi^2_m\), giving the one-sided noncentral Student tail in Eq. (6.18). Eq. (6.12) instead prints one half of a noncentral \(F\) tail under the alternative. Take \(m=1,a=1,\eta=1\) so the energy ratio and its degrees-of-freedom scaling coincide. With \(V=W_0^2,\ W_0\sim N(0,1)\), detection requires \(Z>|W_0|\). The independent unit-variance normals \((Z\pm W_0)/\sqrt{2}\) must both be positive. This gives the exact power \(\Phi(1/\sqrt{2})^2=0.577980\), whereas halving the two-sided probability gives 0.317730. These counterexamples concern the displayed alternative tails for a ray. The unrestricted-subspace distributions in Secs. VII–VIII follow from the independent energies derived above. [Published paper, pp. 2152–2153](https://mountainscholar.org/bitstream/10217/740/1/ECElls00006.pdf#page=7)
