---
id: "STAT-CONTAMMOD-001"
title: "Contamination neighborhoods and a modulus of identifiability"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Compute the exact overlap condition of contamination classes and turn it into a lower bound that persists with unlimited observations."
aliases: ["Huber contamination", "modulus of continuity", "robust minimax rate", "neighborhood intersection"]
prerequisites: ["STAT-MINIMAX-001", "INFO-LECAM-001"]
related_concepts: ["STAT-SCHEFFE-001", "STAT-TFILTER-001"]
sources: ["PAPER-CHEN-GAO-2016"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Contamination neighborhoods and a modulus of identifiability

Let every observed unit independently follow \((1-\epsilon)P_\theta+\epsilon H\) for unknown arbitrary law H on the unit's measurement space. Define \(d=\mathrm{TV}(P_0,P_1)\). A common contaminated law must dominate both \((1-\epsilon)P_0\) and \((1-\epsilon)P_1\). The pointwise maximum of their two densities integrates to \((1-\epsilon)(1+d)\), so such a probability law exists if and only if \(d\le\epsilon/(1-\epsilon)\). Sufficiency follows by filling the remaining probability mass arbitrarily; subtraction and division by ε then gives the contaminant for each hypothesis. This is a geometric statement about all allowable noise distributions. If the inequality holds, the two contaminated product laws can be equal for every sample size. [Chen, Gao & Ren, v2, §3, Theorem 3.2 and modulus following it](https://arxiv.org/abs/1511.04144v2)

For a scalar physical target with difference D, evaluating loss under this common law gives worst-case absolute error at least D/2 by the triangle inequality. Taking the largest target difference among all such pairs defines a modulus of contamination sensitivity. It must be combined with the ordinary finite-sample sampling lower bound. If a robust theory reports a rate in squared loss, square the target separation before comparing it with an amplitude-error rate.

Consider real unit-variance Gaussian means a apart: their TV is \(2\Phi(|a|/2)-1\). Thus at small ε indistinguishable separations can have size of order ε in whitened mean units, since \(2\Phi(|a|/2)-1\sim |a|/\sqrt{2\pi}\). Increasing independent samples can suppress statistical uncertainty and still leave a contamination-dependent mean ambiguity. With a fixed forward response a small singular value magnifies the resulting parameter separation. If H is limited to incoherent single-site glitches, the arbitrary common network distribution used in the proof may lie outside the actual class. Also distinguish per-sample contamination from one adversary corrupting a fixed fraction of entries after seeing the entire record. Identical symbols ε denote different experiments and can yield different lower bounds.
