---
id: "STAT-MINIMAX-001"
title: "Least-favorable noise models and minimax tests"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Specify the uncertainty set and loss before interpreting likelihood clipping as a robust optimal test."
aliases: ["minimax detection", "robust hypothesis testing", "least-favorable distributions", "Huber contamination", "clipped likelihood ratio"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-ROBUST-001", "STAT-INFO-001"]
sources: ["PAPER-FAUSS-2021"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Least-favorable noise models and minimax tests

Let \(P_i\in\mathcal P_i\) vary over specified noise or signal-plus-noise laws. With fixed weights \(w_i>0\), define risk \(R(\phi;P_0,P_1)=w_0E_0\phi+w_1E_1(1-\phi)\). A worst-case requirement minimizes \(\sup_{P_0,P_1}R\). For a robust size constraint instead require \(\sup_{P_0}E_0\phi\le\alpha\) and maximize the minimum power. These are different operating specifications. An LR test against a pair \(Q_0,Q_1\) solves the weighted-risk problem if it attains the saddle inequalities
\[
 R(\phi_*;P_0,P_1)\le R(\phi_*;Q_0,Q_1)\le R(\phi;Q_0,Q_1)
\]
for every admissible pair and rule. The right inequality is simple-hypothesis optimality at the least-favorable pair. The left requires a separate extremal argument in the uncertainty class. Bounding both sides establishes the minimax property without a noise simulation. [Fauß, Zoubir & Poor, v1, §V, Eqs. (14)–(17)](https://arxiv.org/abs/2105.09836v1)

For independent samples and appropriate separated \(\epsilon_i\)-contamination neighborhoods \(P_i=(1-\epsilon_i)P_i^\circ+\epsilon_i H_i\), the least-favorable single-sample likelihood ratio clips a suitably normalized nominal ratio between constants. Accumulating **per-sample** clipped log ratios limits the leverage of one arbitrarily improbable observation. Constants depend on both neighborhoods and the required density normalizations. Clipping only a final sum lets a single sample first dominate the sum. Density bands and divergence balls can instead produce other transformations. The survey's §V.D Eq. (57) builds the product at the least-favorable pair. A block-contamination model allowing whole-record dependence defines another experiment. [Huber's original probability-ratio test](https://doi.org/10.1214/aoms/1177699803)

**Identifiability counterexample.** If the two sets intersect at \(P\), then a uniformly level-\(\alpha\) test has worst-case power at most \(E_P\phi\le\alpha\). A constant random rejection with probability \(\alpha\) attains that value. Under equal prior weights the minimax average error is then \(1/2\). A coherent glitch allowed to have exactly the signal distribution creates this intersection regardless of the computation used. For a GW application define which contamination acts on detector samples, segments or network events, its possible coherence, and how its bound was obtained. No detector-noise neighborhood is empirically identified by the cited survey. This limit and the distinction between record and sample clipping are project arguments.
