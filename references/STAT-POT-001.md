---
id: "STAT-POT-001"
title: "Tail extrapolation from scores above a threshold"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Separate the rate of reaching a threshold, the conditional excess distribution and the transfer from sample tails to event false alarms."
aliases: ["peaks over threshold", "generalized Pareto distribution", "return level", "threshold stability"]
prerequisites: ["STAT-EXTINDEX-001"]
related_concepts: ["STAT-GAPS-001", "STAT-EXTREME-001"]
sources: ["PAPER-SUVEGES-2010"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Tail extrapolation from scores above a threshold

At a fixed search configuration let \(p_u=P_0(X>u)\) and \(Y=X-u\mid X>u\). The conditional survival approximation for high thresholds is \(G_u(y)=(1+\xi y/\sigma_u)^{-1/\xi}\), with \(y\ge0\), \(\sigma_u>0\) and \(1+\xi y/\sigma_u>0\). For \(\xi=0\) the limit is \(\exp(-y/\sigma_u)\). Both \(u\) and \(\sigma_u\) have score units, whereas \(\xi\) is dimensionless. This family arises for marginal laws in an extreme-value domain of attraction. A fitted two-parameter curve at one observed threshold provides no assurance that the asymptotic approximation has begun. [Süveges & Davison, v1, §1 Eq. (1), §§4–5](https://arxiv.org/abs/1010.1357v1)

**Analytical checks.** Under an exact generalized Pareto tail, raising \(u\) to \(v=u+d\) replaces \(G_u(y)\) by \(G_u(d+y)/G_u(d)\). Factoring \(1+\xi d/\sigma_u\) gives the same shape and \(\sigma_v=\sigma_u+\xi d\). For \(0<p_*<p_u\), the marginal score exceeded with probability \(p_*\) is
\[
 u+\sigma_u[(p_u/p_*)^\xi-1]/\xi,
\]
with logarithmic limit \(u+\sigma_u\log(p_u/p_*)\). A negative shape implies a finite endpoint \(u-\sigma_u/\xi\). Distinct shape estimates that are close over sampled excesses can yield widely separated return levels outside them. Joint uncertainty in \(p_u,\xi,\sigma_u\), the threshold selection and the reliance on an extrapolated tail must accompany a FAR statement.

For a fixed stationary epoch, \(n\) scored samples and a small marginal exceedance probability \(p_x\), the cluster approximation gives \(1-\exp(-\theta n p_x)\) for at least one event under its mixing assumptions. Fitting the severity distribution directly to declustered maxima instead needs their occurrence rate and their own fitted tail. Scores pooled over configurations with different tails can exhibit apparent heavy tails even when each configuration has light tails over the observed range. Fit by eligible exposure and predetermined configuration where possible. Block maxima discard all but one score per block and use a GEV approximation; smooth-field upcrossings require local geometrical regularity of the scanned score. These alternative constructions have distinct denominators and diagnostic failures. A single observed high trigger supplies little information about either cluster frequency or excess shape. The threshold-stability and return-level expressions here follow by conditioning and inversion.

## Analysis workflows

- [Calibrating zero-lag candidates with time-shifted backgrounds](methodology/SIGNIFICANCE-SLIDES.md)
