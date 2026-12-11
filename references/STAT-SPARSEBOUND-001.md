---
id: "STAT-SPARSEBOUND-001"
title: "The rare–weak Gaussian mixture detection boundary"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Locate the sparsity and amplitude regimes in which no global test works and identify when tail aggregation outperforms a maximum."
aliases: ["Ingster–Donoho–Jin boundary", "sparse mixture detection", "second moment method", "detection boundary"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["STAT-HC-001", "STAT-BJ-001"]
sources: ["PAPER-DONOHO-JIN-2004"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# The rare–weak Gaussian mixture detection boundary

Observe \(n\) independent real coordinates, each standard normal under noise. Under signal each coordinate independently has law \((1-\epsilon)N(0,1)+\epsilon N(\mu,1)\), with \(\epsilon=n^{-\beta},\ \mu=\sqrt{2r\log n}\), \(1/2<\beta<1\), \(0<r<1\). Amplitudes are in known noise-standard-deviation units. For this triangular array the equal-weight minimum *sum* of errors tends to one below the detection boundary and tends to zero above it. Donoho and Jin cite the likelihood result and prove adaptive higher criticism attains the upper region:
\[
 \rho^*(\beta)=
 \begin{cases}\beta-1/2,&\beta\le3/4,\\
 (1-\sqrt{1-\beta})^2,&\beta>3/4 .
 \end{cases}
\]
The strict inequalities \(r<\rho^*\) and \(r>\rho^*\) leave critical refinements on the curve unspecified. Detection here is a global decision before labeling any coordinate. [Donoho & Jin, v1, §1.1, Eqs. (1.3)–(1.7), Theorems 1.2–1.3 and §2.2](https://arxiv.org/abs/math/0410072v1)

**Where the two branches come from.** At \(x_q=\sqrt{2q\log n}\), \(0<q\le1\), a null exceedance has probability \(n^{-q+o(1)}\). A shifted coordinate exceeds with probability \(n^{-(\sqrt q-\sqrt r)_+^2+o(1)}\). The excess count standardized by the null standard deviation has exponent \(1/2-\beta+q/2-(\sqrt q-\sqrt r)_+^2\). For \(q\ge r\), maximizing over \(q\) gives \(q=\min(4r,1)\), from differentiating \(-q/2-r+2\sqrt{qr}\). A positive exponent yields the two stated branches. At \(q=1\) logarithmic factors and small null counts require separate treatment in a proof. This exponent argument explains the upper region; it cannot establish impossibility for every statistic.

An elementary lower-bound calculation illuminates this distinction. The single-coordinate likelihood ratio is \(1+\epsilon(e^{\mu X-\mu^2/2}-1)\). Its second moment under the null is \(1+\epsilon^2(e^{\mu^2}-1)\). Independence raises this to power \(n\). If \(1-2\beta+2r<0\), the product converges to one, so by Cauchy–Schwarz total variation tends to zero. This argument proves the first branch's impossibility region and misses part of the very sparse region. Rare noise extremes can dominate the ordinary second moment there; sharper lower bounds control or truncate these events. A fixed-size support, contiguous track, correlated dictionary or unknown noise law defines a different joint experiment. Substituting a count of clusters for \(n\) alone cannot transfer the boundary to a GW track search.
