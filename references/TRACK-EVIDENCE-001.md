---
id: TRACK-EVIDENCE-001
title: Marginal evidence and the most probable hidden track
domain: burst-searches
status: source-reviewed
summary: Evaluate whether multiple nearly equal tracks or a single sharp track should
  dominate the scientific comparison.
aliases:
- sum-product recursion
- forward algorithm
- max-product
- Viterbi
- track evidence
- path entropy
prerequisites:
- TRACK-HMM-001
related_concepts:
- BAYES-EVID-001
- BURST-GRAPH-001
sources:
- PAPER-SUVOROVA-HMM
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Marginal evidence and the most probable hidden track

With common fixed design, let the initial probabilities \(\pi_j\) sum to one, let \(A_{ji}\) be column-stochastic, and let \(L_t(j)=p(y_t\mid q_t=j,H_1)/p(y_t\mid H_0)\) be properly specified segment likelihood ratios. Conditional independence of segments under the modeled path and under the null gives total evidence
\[
B=\sum_q w(q),\qquad w(q)=\pi_{q_1}L_1(q_1)\prod_{t=2}^T A_{q_t q_{t-1}} L_t(q_t).
\]
The forward vector starts at \(a_1(j)=\pi_j L_1(j)\) and evolves as \(a_t(j)=L_t(j)\sum_iA_{ji}a_{t-1}(i)\). Sum its final components for \(B\). The source's Viterbi recursion instead replaces predecessor sums by maxima and optionally stores a maximizing predecessor, obtaining \(M=\max_qw(q)\). The two evaluate different functions of an identical physical path model. [Suvorova et al., §II, Eqs. (4)–(5) and Viterbi recursion](https://arxiv.org/abs/1606.02412v1)

For \(B>0\), \(M/B\) is the posterior probability of the single most likely complete path, conditional on \(H_1\) and this model. If there are \(N\) supported paths then \(1\le B/M\le N\) whenever \(M>0\); the upper limit holds for equal path weights. Two sets of weights \((0.6,0.01)\) and \((0.4,0.4)\) reverse order between M and B. Use logarithms with log-sum-exp for evidence, or max-plus arithmetic for the best path. Calibrating one ranking does not order the other.

The CW implementation uses a segment score proportional to \(\exp(\mathcal F)\), where the amplitudes inside \(\mathcal F\) were maximized. Treating such an exponentiated score as an emission potential produces a valid ranking by path sum, but calling it a Bayes factor requires a normalized signal density relative to the null and a consistent amplitude prior. A factor common to all states in one segment cancels in the posterior track at that fixed record and can still alter comparisons between records through \(B\). Long-lived shared amplitudes or phase continuity can couple segments even after the frequency path is specified. Augment the state, integrate those parameters jointly, or label the independent-segment construction as an approximation. Neither recursion alone supplies a background for multiple searched bands and drift choices.

[Inspected source edition](https://arxiv.org/abs/1606.02412v1)
