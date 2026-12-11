---
id: "STAT-FDR-001"
title: "False discoveries across a prespecified family of searches"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Control the expected fraction of mistaken rejections or the chance of any mistake using valid p-values for the complete individual searches."
aliases: ["false discovery rate", "Benjamini–Hochberg", "multiple-hypothesis testing", "familywise error rate", "Bonferroni", "catalog selection"]
prerequisites: ["STAT-TRIALS-001"]
related_concepts: ["STAT-EXTREME-001", "BAYES-SELECT-001"]
sources: ["PAPER-BENJAMINI-HOCHBERG-1995"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# False discoveries across a prespecified family of searches

Fix \(m\) scientific hypotheses (for example one per prespecified independent observing target), each with a dimensionless p-value superuniform under its own null. Let \(R\) be the number of rejections, \(V\) the number corresponding to true nulls, and \(m_0\) the count of true nulls. The familywise error rate is \(P(V\ge1)\). The false discovery rate (FDR) is \(E[V/\max(1,R)]\). Under the global null these coincide, since then \(V=R\). Neither supplies a particular candidate's posterior probability of astrophysical origin. A cut at \(\alpha/m\) bounds familywise error by the union bound under arbitrary dependence.

At a target \(q\), sort the p-values ascending. Take the largest \(k\) with \(p_{(k)}\le kq/m\), reject all ranks through \(k\), and reject none when no rank qualifies. With independent valid null p-values independent of the alternative p-values this controls FDR at \(m_0 q/m\) or below. To see the key step, replace a true-null \(p_i\) by zero and call the resulting rejection count \(R_i\ge1\). Whenever \(i\) is rejected the original count equals \(R_i\), and rejection occurs precisely when \(p_i\le qR_i/m\). Conditional on the other p-values, \(E[1_{\{i\ {\rm rejected}\}}/R_i]\le q/m\). Sum over the true nulls. Sorting costs \(O(m\log m)\). The original theorem and the dependence extension have different hypotheses. [Benjamini & Hochberg, journal pp. 291–293, §3.1, procedure (1), Theorem 1](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) · [Benjamini & Yekutieli on dependence](https://doi.org/10.1214/aos/1013699998)

**A GW selection trap.** Suppose each hypothesis reports the smallest p-value among \(n\) independent uniform-noise templates. Its unadjusted CDF is \(1-(1-u)^n\); for \(n>1\) this exceeds \(u\). Even independent targets then violate the input premise. Calibrate each target's sky, time and morphology scan first, define disjoint hypotheses and document shared detector backgrounds before claiming the original independent-test guarantee. Clustered triggers selected from the same observation may have random multiplicity as well as dependence. A false-alarm rate in inverse observing time requires a sampling model before it can enter any p-value procedure. The leave-one-out proof and the template-minimum counterexample are independent arguments. The source tested independent simulated comparison families.
