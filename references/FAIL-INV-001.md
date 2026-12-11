---
id: FAIL-INV-001
title: A penalty assigns a transient to a component with no physical identification
summary: Low rank, sparsity and dictionary membership can describe the same observed signal.
sources: [PAPER-CANDES-RPCA-2011, PAPER-CANDES-ROMBERG-TAO-2006, PAPER-TORRES-FORNE-2016]
related_concepts: [INV-FACTORS-001, INV-SPARSE-001, NET-RANK-001]
---

A single short coherent transient in a detector-by-segment matrix can occupy one column. Its matrix has rank one and sparse support. In principal component pursuit the choice between the two pure assignments depends on the ratio of the nuclear and entrywise norms. Changing the penalty can move the same measured strain from one inferred component to another. In a projected dictionary, distinct source atoms with identical detector responses give the analogous ambiguity even without noise.

Inspect atom overlaps after applying the response and inspect localization of singular vectors in the basis used to define sparse support. Report waveform retention under changes of penalty at fixed data. Additional independent response diversity or a physical glitch model can help if it distinguishes the explanations. Such constraints cost sensitivity to signals outside the assumed family. An improved fit or a stable optimizer alone cannot establish which process produced the transient. [Sparse recovery theorem](https://arxiv.org/abs/math/0503066v2) · [Principal component pursuit, §1.3](https://arxiv.org/abs/0912.3599v1)
