---
id: ML-BATCH-ACQUIRE-001
title: Joint information and redundant batches of candidate labels
domain: machine-learning
status: source-reviewed
summary: Count the label information shared across review candidates and identify
  conditions behind a greedy acquisition guarantee.
aliases:
- BatchBALD
- submodular acquisition
- batch active learning
- duplicate candidates
prerequisites:
- ML-BALD-001
related_concepts:
- ML-VIEWS-001
- STAT-INFO-001
sources:
- PAPER-KIRSCH-BATCHBALD
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Joint information and redundant batches of candidate labels

For a fixed pool of inputs and frozen weight posterior, let \(Y_A\) denote labels at a selected subset \(A\). The goal is \(F(A)=I(Y_A;W\mid X_A,D)\) with pool covariates treated as fixed design. Under conditional label independence given \(W\), \(F(A)=H(Y_A)-\sum_{i\in A} E_W H(Y_i\mid W)\), suppressing the fixed covariates. The gain of adding \(j\) is \(H(Y_j\mid Y_A)-E_W H(Y_j\mid W)\). Conditioning the first entropy on more labels can only reduce it; the second term is unchanged. This establishes diminishing returns. Mutual information is nonnegative, so with an exact utility, cardinality budget and the stated assumptions, greedy maximization has the classical \(1-1/e\) approximation guarantee relative to the optimal joint-information batch. [Kirsch et al., §3 and Appendix A](https://arxiv.org/abs/1906.08158v2)

Suppose two duplicate candidates each have a label deterministically equal to one unknown fair bit \(W\). Marginal BALD gives one bit for each, while the pair together gives one. If another candidate identifies an independent bit in a two-parameter model, the diversified pair can instead recover two bits. Conditional independence is compatible with deterministic duplicates when all common label variation is included in \(W\); repeated measurements of one glitch with unmodeled shared annotation error violate that assumption. In the latter case the entropy decomposition and submodularity proof require reconsideration.

A review batch from neighboring windows or simulated injections can accidentally contain many copies of one physical event. Track event identities, shared instrument states and label costs; grouping before acquisition may change the relevant utility. Estimating the joint entropy over labels is more demanding than evaluating marginals and approximate posterior draws change the numerical selection. The theoretical guarantee applies to information under the model, not to the subsequent reduction in detector false alarms or to achieving a particular recall. Evaluate later classifiers on independently chosen event groups if reporting population performance.

[Inspected source edition](https://arxiv.org/abs/1906.08158v2)
