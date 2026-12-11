---
id: "PROB-SCATTER-001"
title: "Shape and scale in compound Gaussian noise"
domain: "probability"
status: "literature-synthesis"
summary: "Separate a random texture from detector covariance shape and identify which nuisance a robust scatter fit actually removes."
aliases: ["compound Gaussian", "spherically invariant random vector", "Tyler scatter", "M-estimator", "robust covariance estimation", "texture", "elliptical distribution"]
prerequisites: ["STAT-GAUSS-001"]
related_concepts: ["STAT-ROBUST-001", "STAT-KELLY-001", "PROB-ADAPT-001"]
sources: ["PAPER-OLLILA-TYLER-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Shape and scale in compound Gaussian noise

For a zero-mean network coefficient \(x=\sqrt{\tau}\,Lz\in\mathbb C^p\), take \(z\sim\mathcal{CN}(0,I_p)\), independent scalar \(\tau>0\), and \(C=LL^H\succ0\). Conditional on \(\tau\), \(x\) is Gaussian with scatter \(\tau C\). With \(q=x^HC^{-1}x\), the marginal density is \(\{\pi^p\det C\}^{-1} E[\tau^{-p}\exp(-q/\tau)]\). Thus channels in a diagonalized \(C\) can have dependent energies even with zero cross-correlation. The pair \((a C,\tau/a)\) defines the same law at any \(a>0\). When \(E\tau\) exists, covariance equals \(E\tau\, C\). Without this moment the shape can still be defined. Use coefficient-squared units for \(C\) and dimensionless texture, or nondimensionalize coefficients before imposing a shape normalization.

For nonzero secondary vectors \(x_j\) with known center, an M-estimate minimizes \(\log\det C+K^{-1}\sum_j \rho(q_j)\). Differentiation gives
\[
  \widehat C=K^{-1}\sum_j u(q_j)x_jx_j^H,\qquad
  q_j=x_j^H\widehat C^{-1}x_j,\quad u=\rho'.
\]
Gaussian \(u=1\) gives the empirical second moment. For Tyler \(u=p/q\), replacing each \(x_j\) by any nonzero scalar multiple leaves its contribution unchanged. Multiplying the solution itself by a common scalar also solves the equation. Choose a scale constraint such as \(\mathrm{tr}\widehat C=p\) in dimensionless coordinates. The estimate uses directions and discards individual radial energies. A nonsingular unregularized solution requires adequate angular support. For uniqueness up to scale under the usual strict condition, the fraction of samples in every proper nonzero subspace of dimension \(d\) must be less than \(d/p\). General-position \(K>p\) suffices. Identical sample directions cannot yield a full-rank solution. [Ollila & Tyler, v3, §§II–V and conditions A–B](https://arxiv.org/abs/1405.2528v3)

**Applying the shape.** Iterate weighted outer products with Cholesky solves and renormalize each update. Forming a dense update costs \(O(Kp^2+p^3)\). In limited training, adding a fixed identity target regularizes small eigenvalues but singles out a metric: for nonunitary \(A\), generally \(AIA^H\ne I\). A false-alarm guarantee based on arbitrary congruence invariance therefore needs rederivation. Fit shape and a radial law or an independent physical scale before assigning a Gaussian-energy likelihood. If texture is common within a time block, training vectors and scored pixels can share a scale fluctuation. A single angular estimate cannot recover time-dependent strain variance. The generative density, rescaling nonidentifiability and fixed-target counterexample are project derivations. The source evaluates regularized scatter with a normalized radar detector. Transferring it to coherent GW data requires characterizing off-source angular homogeneity and signal leakage.
