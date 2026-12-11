---
id: ML-BALD-001
title: Information gain from requesting a scientific label
domain: machine-learning
status: source-reviewed
summary: Separate label ambiguity from model disagreement when choosing data for human
  review or additional simulations.
aliases:
- BALD
- active learning
- epistemic information
- predictive entropy
prerequisites:
- ML-PRED-VARIANCE-001
related_concepts:
- ML-BATCH-ACQUIRE-001
- STAT-INFO-001
sources:
- PAPER-KIRSCH-BATCHBALD
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Information gain from requesting a scientific label

For an unlabeled fixed input \(x\) and training set \(D\), a Bayesian model gives a weight posterior \(W\) and predictive label law \(p(y\mid x,W)\). The expected gain in information about \(W\) from observing \(Y\) is
\[
I(Y;W\mid x,D)=H\!\left(E_W p(\cdot\mid x,W)\right)-E_W H(p(\cdot\mid x,W)).
\]
It is the mean KL divergence of the weight-conditional predictions from their mixture. Use the same log base throughout to obtain nats or bits. This is BALD's acquisition utility; it concerns what a label teaches the model at that input. [Kirsch, van Amersfoort and Gal, §2](https://arxiv.org/abs/1906.08158v2)

Consider equally weighted parameter values and binary labels. If both predict a fair coin, total entropy is one bit and conditional entropy is one, giving zero gain. If one predicts label zero with certainty and the other predicts label one, total entropy remains one bit yet the conditional entropy vanishes. This separates disagreement over model parameters from irreducible label ambiguity. A noise artifact that confuses two training models may be a high-value review target and a poor astrophysical candidate. Conversely an extraordinarily significant event can have negligible utility if all models agree on its class. Which outcome is desirable depends on the objective.

For finite posterior draws, average class probability vectors before computing the marginal entropy; averaging entropies instead computes the subtracted term. Dependence on poorly calibrated posterior weights and on a simulator's injection prior should be recorded. An acquisition process that preferentially reviews uncertain triggers produces a selected sample. Its labels do not measure performance on the entire stream or a population false-alarm probability unless selection and unlabeled exposure are appropriately accounted for. When the intended utility concerns precision on one physical parameter rather than entropy about model weights, a different acquisition criterion can be justified by the loss of that measurement.

[Inspected source edition](https://arxiv.org/abs/1906.08158v2)
