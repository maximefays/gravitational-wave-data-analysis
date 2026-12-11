---
id: "STAT-EXTINDEX-001"
title: "Clustered exceedances and the extremal index"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Count rare clusters from the no-exceedance probability and distinguish clustered extremes from a change in the one-point tail."
aliases: ["extremal index", "compound Poisson limit", "effective trials", "cluster arrival rate"]
prerequisites: ["STAT-EXTREME-001"]
related_concepts: ["STAT-GAPS-001", "STAT-TRIALS-001"]
sources: ["PAPER-FERRO-SEGERS-2003"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Clustered exceedances and the extremal index

For stationary null scores \(X_i\) in their natural order, choose levels \(u_n\) with \(n\bar F(u_n)\to\tau>0\). If \(P(\max_{i\le n}X_i\le u_n)\to\exp(-\theta\tau)\) with the same \(\theta\) across admissible levels, \(\theta\in[0,1]\) is the extremal index. The marginal expected number of exceedances tends to \(\tau\). When cluster arrivals have a Poisson limit with convergent mean multiplicities, their expected number tends to \(\theta\tau\), and the mean multiplicity of a typical arriving cluster tends to \(1/\theta\) for \(\theta>0\). Selecting a random exceeding pixel instead samples clusters in proportion to size. The definition concerns a joint tail limit. Pairwise Pearson correlation and an effective sample size for the sample mean each answer other questions. [Ferro & Segers, pp. 545–547, Theorem 1](https://doi.org/10.1111/1467-9868.00401)

**An exactly tractable overlapping search.** Let \(Z_j\) be independent with continuous CDF \(G\) and set \(X_i=\max(Z_i,\ldots,Z_{i+m-1})\). This is a fixed-width window detector on independent innovations. Its marginal CDF is \(G^m\). Its maximum over \(n\) windows has CDF \(G^{n+m-1}\), by counting distinct innovations. At levels with \(n(1-G^m)\to\tau\), expansion at \(G=1\) gives \(n(1-G)\to\tau/m\). Hence \(\theta=1/m\). In finite samples, raising the marginal CDF to \(n/m\) misses an endpoint factor \(G^{m-1}\). For smooth score fields, a geometrical upcrossing calculation instead uses level crossings per unit parameter length. The two calculations use different limiting operations. In particular, changing the pixel spacing with \(n\) changes the discrete process to which the extremal-index limit applies.

**Epochs and exposure.** For independent null epochs with \(n_e\) eligible bins, common reporting cut \(u\), epoch-specific tails \(p_e(u)\) and positive indices \(\theta_e\), multiplying epoch no-event probabilities gives the approximation \(P(M>u)\simeq1-\exp[-\sum_e\theta_e n_ep_e(u)]\). The exponent counts expected clusters, and dividing it by total eligible seconds gives an average arrival rate. Multiply probabilities only for independent epochs or justify negligible dependence across boundaries. Adjacent gaps, common background fits, changing detector states and maximization over sky belong in the score process. Clustering scores first and applying the original pixel-level cluster correction again counts the same dependence twice. The moving-maximum derivation and epoch extension are analytical project arguments. Application to a GW ranking requires off-source evidence on the relevant tail and epoch stability.

## Analysis workflows

- [Calibrating zero-lag candidates with time-shifted backgrounds](methodology/SIGNIFICANCE-SLIDES.md)
