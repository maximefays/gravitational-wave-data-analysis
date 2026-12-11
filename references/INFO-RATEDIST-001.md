---
id: "INFO-RATEDIST-001"
title: "A rate–distortion budget for waveform compression"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Relate a bit budget to achievable mean-square fidelity and identify directions that an optimal distortion code discards entirely."
aliases: ["rate distortion", "reverse water filling", "Gaussian source coding", "quantization"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-REMOTE-001", "INFO-BOTTLENECK-001"]
sources: ["PAPER-SONG-2017"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# A rate–distortion budget for waveform compression

For a memoryless source vector X and a fixed distortion \(d(X,\widehat X)\), the rate–distortion function is the infimum of \(I(X;\widehat X)\) over conditional reproduction laws satisfying \(Ed\le D\). The operational interpretation is asymptotic block coding at a prescribed average distortion, with the rate per source vector. A single event telemetered at a fixed worst-case error has a different specification. For a zero-mean real Gaussian scalar of variance λ and mean-square distortion \(0<D<\lambda\), the answer in bits per draw is \(R(D)=\tfrac12\log_2(\lambda/D)\). At \(D\ge\lambda\), sending only the mean costs zero bits. [Song et al., v1, §II, Eqs. (6)–(9)](https://arxiv.org/abs/1707.00420v1)

To derive the scalar lower bound, \(I(X;\widehat X)=h(X)-h(X|\widehat X)\) and \(h(X|\widehat X)=h(X-\widehat X|\widehat X)\le h(X-\widehat X)\le\tfrac12\log(2\pi eD)\), using Gaussian maximum entropy at a fixed variance. Equality is realized by a backward Gaussian channel \(X=\widehat X+E\) with independent Gaussian \(E\sim N(0,D)\) and \(\widehat X\sim N(0,\lambda-D)\). For joint real Gaussian vectors diagonalize the source covariance and allocate coordinate distortion \(d_j=\min(\lambda_j,\gamma)\) at water level γ. With *total* squared error \(D=\sum d_j\) and \(R=\frac12\sum_j[\log_2(\lambda_j/\gamma)]_+\). Mean per-coordinate distortion divides D by dimension. The λ and γ values have squared measurement units.

A measurement coordinate below the water level receives no rate even if its small variance is concentrated in an intrinsically rare signal class. For example, append a low-variance coordinate that alone distinguishes a class label to a high-variance, label-independent noise coordinate. The mean-square source code can use its entire budget on that noise coordinate. This qualitative failure transfers even when the binary-mixture source itself ceases to be Gaussian; the exact water-filling formula must then be rederived. Change the distortion to the desired target, or model label relevance explicitly. Source coding optimality at a given distortion has no automatic fixed-FAR interpretation.
