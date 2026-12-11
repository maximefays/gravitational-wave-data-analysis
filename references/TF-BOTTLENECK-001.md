---
id: TF-BOTTLENECK-001
title: Uniform map error and persistent-feature survival
domain: signal-processing
status: source-reviewed
summary: Use bottleneck stability to transfer a simultaneous uncertainty band from
  a scalar image into a topological existence statement.
aliases:
- bottleneck stability
- persistence diagram distance
- topological confidence band
- diagonal matching
prerequisites:
- TF-FILTRATION-001
related_concepts:
- TF-GRAM-LAW-001
- STAT-TRIALS-001
sources:
- PAPER-FASY-PERSISTENCE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Uniform map error and persistent-feature survival

Take two tame real functions \(f,g\) on the same finitely triangulable domain, with the same homology convention. The distance between their persistence diagrams in a given degree is the minimum over matchings, including arbitrarily many diagonal points, of the maximum \(\ell_\infty\) displacement in birth/death coordinates. The stability theorem gives \(d_B(D(f),D(g))\le\|f-g\|_\infty\). The mechanism is already visible in the inclusions \(\{f\le u\}\subseteq\{g\le u+\epsilon\}\subseteq\{f\le u+2\epsilon\}\) when \(\|f-g\|_\infty\le\epsilon\). Diagram stability is the source-supported result upgrading those interleaved filtrations to a matching. [Fasy et al., Theorem 2 and §4](https://arxiv.org/abs/1303.7117v3)

A finite point \((b,d)\) is at distance \((d-b)/2\) from the diagonal for a sublevel filtration; the nearest diagonal point is the midpoint. Consequently if \(\|\hat f-f\|_\infty\le c\), every empirical bar of length **strictly** greater than \(2c\) must match an off-diagonal population bar. This explains the factor two in the persistence threshold. It gives no spatial confidence region for an individual ridge or a unique matching. A pair of nearly equal nearby bars can exchange labels inside the same bottleneck ball.

The scientific transfer requires a *simultaneous* sup-norm uncertainty bound for the actual estimated map, its interpolation and its target. A quantile of one pixel estimates the wrong extreme for many pixels. Even for \(m\) iid unit normals, \(\Pr(\max_i |Z_i|\le c)=[2\Phi(c)-1]^m\) rather than the one-pixel probability. Redundant time-frequency maps have additional dependence. The cited paper develops confidence sets for distance functions or smoothed densities from sampled points; its resampling model cannot be used directly on overlapping strain pixels. At fixed smoothing scale the target becomes a smoothed population field, which may merge a narrow signal with broad noise. A bar persisting beyond that confidence band represents a feature of that target under the estimation assumptions. An instrumental line can produce precisely such a population feature and still be background for an astrophysical search.

[Inspected source edition](https://arxiv.org/abs/1303.7117v3)
