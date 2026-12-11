---
id: "INFO-JS-001"
title: "Information about a binary label and the Jensen–Shannon divergence"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Convert expected optimal label log loss into a prior-weighted divergence and detect misleading dependence on injected class prevalence."
aliases: ["Jensen–Shannon divergence", "Shannon entropy", "conditional entropy", "classification log loss"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-BOTTLENECK-001", "ML-MIXTURES-001"]
sources: ["PAPER-TISHBY-2000"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Information about a binary label and the Jensen–Shannon divergence

Let Y indicate two simple hypotheses with prior probability \(P(Y=1)=w\). With conditional data laws \(P_0,P_1\), let \(M=(1-w)P_0+wP_1\). By Bayes' rule the expected information in one observation about the label is
\[
 I(Y;X)=(1-w)D(P_0\Vert M)+wD(P_1\Vert M).
\]
This prior-weighted Jensen–Shannon divergence equals \(H_b(w)-H(Y|X)\), where \(H_b(w)=-w\log w-(1-w)\log(1-w)\). The result is finite, including for disjoint supports. For equal priors it is at most \(\log 2\) nats, achieved exactly when the label is perfectly recoverable. The derivation is a binary-model specialization of the source's mutual-information and predictive KL identities. [Tishby et al., v1, §§1–3](https://arxiv.org/abs/physics/0004057v1)

For any probabilistic classifier \(q(y|x)\), its expected negative log probability of the true label equals \(H(Y|X)+E_X D(p(y|X)\Vert q(y|X))\). The reduction from an optimal prior-only predictor therefore lower-bounds true label information, with equality for the calibrated true conditional distribution. Evaluation on the training data can make empirical negative log loss overly optimistic. Dividing by the natural log of two converts nats to bits. Differential entropy of a continuous waveform coordinate can change under unit conversion, but this binary information is invariant under invertible transforms of X.

Balanced injections alter w and hence M even if both conditional data laws stay fixed. In the disjoint-support limit with rare astrophysical prior w, the class can still be recovered perfectly while per-record information tends to zero as \(H_b(w)\). A small average information number therefore does not imply poor separability, and a high validation information number under balanced training does not fix a FAR threshold under natural prevalence. A denoiser can remove information about a particular waveform morphology without changing the binary label information for this pair of laws. Compare information under the scientific label definition, prior, observing state and population, and measure its decision-specific effect separately.
