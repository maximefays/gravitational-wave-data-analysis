---
id: TRACK-PATH-NULL-001
title: The distribution of a selected path and shared predecessor scores
domain: burst-searches
status: source-reviewed
summary: Locate exactly where a fixed-path chi-square law ceases to describe the loudest
  terminal track.
aliases:
- Viterbi endpoint distribution
- shared prefix
- path covariance
- winner selection
prerequisites:
- TRACK-HMM-001
- STAT-TRIALS-001
related_concepts:
- BURST-POWER-001
- TRACK-EVIDENCE-001
sources:
- PAPER-SUVOROVA-HMM
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# The distribution of a selected path and shared predecessor scores

Suppose a fixed path through independent real Gaussian noise segments uses one coherent \(2\mathcal F\) per segment, each central \(\chi^2_4\) for the frozen regular four-amplitude design. Along a predetermined \(k\)-segment path their sum is \(\chi^2_{4k}\). With deterministic correctly modeled signal it is noncentral, with noncentralities added. These laws require the scores to be in \(2\mathcal F\) units, not exponentiated or normalized posterior probabilities. If two fixed paths share \(j\) segments and their other cells are independent, their sums have covariance \(8j\) in pure noise since \(\mathrm{Var}(\chi^2_4)=8\). Real template bins may be correlated even without exact cell sharing.

At two time steps with exchangeable allowed transitions from each of two initial states to each of two final states, write the first two independent noise scores \(X_1,X_2\), and final two \(Y_1,Y_2\). Apart from equal constants, terminal Viterbi scores are \(V_1=\max(X_1,X_2)+Y_1\) and \(V_2=\max(X_1,X_2)+Y_2\). Their maximum is \(\max X+\max Y\), and their ordering depends only on the final increments. An independent comparison of two fixed path sums uses both first-step fluctuations and gives another experiment. This is a reduced allowed-transition model with shared prefixes, a mechanism present whenever two candidate endpoints use common predecessor histories.

Suvorova et al. explicitly acknowledge in §III.C that maximization and overlapping paths change the PDF and defer an extreme-value treatment. Equation (33), used for the probability of no outlier in §III.D, integrates a noncentral chi-square density against a power of a central CDF. That integral is exact for a fixed independent noncentral score competing with independent central scores of the specified degrees of freedom. Extending it to optimized overlapping terminal scores requires another argument or empirical calibration of that specific track search. This scope assessment uses the inspected preprint and supplies no general formula for a Viterbi false alarm. [Suvorova et al., Eqs. (31)–(33)](https://arxiv.org/abs/1606.02412v1)

For a search report the number of segments, admissible starts and ends, transitions, emissions, detection ranking and searched bands. A high terminal score may coexist with a large path localization error. Evaluate the latter conditioned on selection separately from sensitivity at a fixed false-alarm rate. Segment energy can increase while all retained frequencies follow a stable instrumental line.

[Inspected source edition](https://arxiv.org/abs/1606.02412v1)
