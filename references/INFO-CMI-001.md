---
id: "INFO-CMI-001"
title: "Conditional information and measurements that become useful together"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Quantify the incremental information from a second detector or representation after the first and distinguish redundancy from marginal independence."
aliases: ["conditional mutual information", "chain rule", "synergistic observations", "joint measurement"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-BOTTLENECK-001", "INFO-JS-001"]
sources: ["PAPER-TISHBY-2000"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Conditional information and measurements that become useful together

For label Y and two observations X,W, the incremental information is \(I(Y;W|X)=E_{x,w}D(p(y|x,w)\Vert p(y|x))\) in nats. The chain rule \(I(Y;X,W)=I(Y;X)+I(Y;W|X)\) follows by factoring the posterior-to-prior ratio. This is the expected reduction in optimal log loss when W is additionally available, normalized under the specified joint law. It is zero precisely at conditional independence subject to the ordinary regularity of conditional laws. It can be larger or smaller than the marginal \(I(Y;W)\); marginal usefulness alone cannot rank channels for addition to a network. The source's predictive-distortion identity is a special case for a summary of one observation. [Tishby et al., v1, §§2–3, Eqs. (14)–(19)](https://arxiv.org/abs/physics/0004057v1)

**A coherence-only signal.** Let Y and X be independent fair signs and let W=YX. X alone and W alone each have zero mutual information with Y, but their product is exactly Y. Conditional information from W given X is \(\log 2\). If instead W duplicates X, then for any joint Y,X the conditional information vanishes even if the marginal \(I(Y;W)\) is high. A common environmental field, a common astrophysical phase and instrumental noise can all generate inter-channel structure. The sign model shows that processing each marginal independently and retaining only single-detector label scores may irreversibly erase a useful coherence signature. It gives no evidence that observed coherence is astrophysical.

If the observing state E is observed, \(I(Y;W|X,E)\) measures incremental value conditional on comparable states. The average over E uses the evaluation population's state frequencies. Missing sensors, conditional data-quality cuts or independent signal injections assigned preferentially to quiet states can make E itself predictive of Y. A classifier can then appear informative through state metadata rather than strain. An information estimate averaged over separable loud injections can conceal zero conditional information in a faint-signal subgroup, and histogram or density model choices can strongly affect finite-sample estimates. The identities concern true laws; they supply neither an estimator nor a claimed improvement in event sensitivity.
