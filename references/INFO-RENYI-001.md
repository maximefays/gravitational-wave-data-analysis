---
id: "INFO-RENYI-001"
title: "Rényi orders as likelihood-ratio moments"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Choose a divergence order according to the likelihood tails, overlap or catastrophic density-ratio bound relevant to the scientific decision."
aliases: ["Rényi divergence", "chi-squared divergence", "essential supremum", "likelihood moments"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-HELLINGER-001", "INFO-CHERNOFF-001"]
sources: ["PAPER-VANERVEN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Rényi orders as likelihood-ratio moments

For common densities \(p,q\) and \(0<s<\infty,s\ne1\), the order-s divergence in nats is \(D_s(P\Vert Q)=\log\int p^s q^{1-s}/(s-1)\). When \(P\ll Q\), it is a normalized logarithmic moment of \(L=p/q\) under \(Q\). The roles of \(P\) and \(Q\) matter. For \(s>1\), positive P-mass at q=0 forces an infinite divergence. Under appropriate finiteness the limit at 1 gives ordinary KL; the order-zero limit measures \(-\log Q(p>0)\), and order infinity is the log essential supremum of the likelihood ratio with an appropriate infinity convention. Order two gives \(\log(1+\chi^2(P\Vert Q))\). A small ordinary KL can coexist with a large or infinite order-two divergence if a rare observation has an exceptionally large likelihood ratio. [van Erven & Harremoës, v2, §§II–III, Theorems 3–6, 9](https://arxiv.org/abs/1206.2459v2)

For a summary \(T\), the induced LR is \(E_Q[L\mid T]\). Jensen on \(x^s\) for \(s>1\) bounds its moment by that of \(L\); for \(0<s<1\) concavity reverses the moment inequality and the negative denominator reverses it back. Thus a deterministic compression cannot increase this divergence. Independent product likelihoods factorize their moments and divergences add. Overlapping time-frequency tiles and a shared estimated noise spectrum prevent that factorization in general.

**A usable probability transfer.** For \(s>1\), Hölder gives
\[
 P(A)=E_Q[L1_A]\le e^{(s-1)D_s/s} Q(A)^{1-1/s}.
\]
If a noise state has small validation false-alarm probability \(Q(A)\), this inequality upper-bounds the rate under another state \(P\) only if a credible divergence upper bound is available for that *direction*. At \(s=\infty\) the limit is \(P(A)\le\|L\|_\infty Q(A)\). A rare class of glitches absent under Q can make this bound vacuous. In a real equal-covariance Gaussian mean shift of whitened norm \(a\), \(\log L\sim N(-a^2/2,a^2)\) under Q. Its moment-generating function gives \(D_s=sa^2/2\), finite for every finite order but infinite at infinity for \(a\ne0\). This example explains why an across-the-board multiplicative FAR guarantee may fail even when the states differ by a small finite shift.
