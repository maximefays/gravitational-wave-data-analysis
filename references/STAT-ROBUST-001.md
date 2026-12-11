---
id: "STAT-ROBUST-001"
title: "Locally optimal detection with heavy-tailed residuals"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Derive the score from the residual density and identify when clipping, downweighting or sign detection preserves weak-signal information."
aliases: ["locally most powerful", "non-Gaussian likelihood", "Student t noise", "location score", "bounded influence", "glitch-resistant matched filtering"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["PROB-SCATTER-001", "STAT-MINIMAX-001", "SGWB-SCORE-001"]
sources: ["PAPER-ALLEN-2002"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Locally optimal detection with heavy-tailed residuals

In a prescribed real record \(x_i=a s_i+n_i\) take fixed \(s_i\) in the same strain units as \(x_i\), positive dimensionless amplitude \(a\), and independent noise densities \(f_i\). Differentiating the likelihood under the integral gives the power slope at zero as \(E_0[\phi U]\), where \(U=-\sum_i s_i(\log f_i)'(x_i)\). At fixed \(E_0\phi=\alpha\), select the largest \(U\) to maximize this slope. This requires differentiability in the integrated model, fixed support or justified boundary handling, and a specified alternative direction. Symmetric mixtures of positive and negative signals cancel this first derivative. Their first informative term can be quadratic. A zero-mean stochastic signal likewise requires an expansion in variance or the first nonzero density derivative. [Allen et al., v2, §II.A Eqs. (2.4)–(2.11) and §III.A](https://arxiv.org/abs/gr-qc/0105100v2)

| Noise law for one residual \(x\) | Score contribution divided by \(s_i\) | Large-residual behavior |
|---|---|---|
| Gaussian with variance \(\sigma^2\) | \(x/\sigma^2\) | Linear |
| Laplace with scale \(b\) | \(\mathrm{sgn}(x)/b\) almost everywhere | Bounded |
| Student \(t_\nu\) with scale \(b\) | \((\nu+1)x/(\nu b^2+x^2)\) | Tends to zero |
| Two zero-mean Gaussians | \(x\sum_j P(j\mid x)/\sigma_j^2\) | Eventually linear with the broad component's slope |

These formulas follow by differentiating each normalized density. In the Student model \(b\) is a scale, and variance exists only for \(\nu>2\). The Student and mixture scores can downweight a large observation very differently. The derivative of the negative log density has inverse strain units. Multiplying by the waveform makes \(U\) dimensionless.

**Influence on estimation.** For a location functional \(T(F)\) defined by \(E_F[\psi(X-T)]=0\), contaminate \(F\) with a point mass at \(z\) of fraction \(\epsilon\). Implicit differentiation gives \(\mathrm{IF}(z;T,F)=\psi(z-T)/E_F[\psi'(X-T)]\) for a differentiable score and nonzero finite denominator. A bounded score then bounds infinitesimal influence. This derivative describes local contamination sensitivity of an *estimator*. The LMP calculation describes a test's derivative with respect to *signal amplitude*. Neither establishes worst-case optimality over a specified noise neighborhood.

For correlated noise the joint log-density gradient replaces the sum of independent marginal scores. Linear whitening makes components uncorrelated when second moments exist. Independence requires more structure. A large coherent burst may be downweighted by the same nonlinearity as a glitch. Calibrate the chosen template, score fitting and scan on the corresponding background, with injections across amplitude and duration. The source studies non-Gaussian mixtures and robust cross-correlation in idealized GW models. The Student formula and influence derivative above are independent analytic extensions.
