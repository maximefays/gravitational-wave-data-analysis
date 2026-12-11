---
id: FAIL-SHARED-PREFIX-001
title: Treating optimized terminal tracks as independent fixed paths
summary: Maximization over shared predecessor scores can couple endpoints even for independent emission cells.
related_concepts: [TRACK-PATH-NULL-001, TRACK-EVIDENCE-001, BURST-GRAPH-001]
sources: [PAPER-SUVOROVA-HMM]
---

For two times, two states, equal transition weights and both endpoints accessible from both starts, write the first emissions \(X_i\), the last \(Y_j\). After maximization over starts, \(V_j=\max_iX_i+Y_j\) up to a common constant. The same random prefix appears at both endpoints. Their difference cancels the entire first interval. Treating them as independent two-step sums both double-counts the prefix and misses that it was selected.

Inspect the dynamic programming recursion and which emissions can appear in more than one candidate. Derive a probability on the actual graph or calibrate the entire search including preprocessing and band selection. A fixed-path null remains a valid check on an independently frozen path. It does not specify the maximized search tail. [Suvorova et al., §III.C–D](https://arxiv.org/abs/1606.02412v1)
