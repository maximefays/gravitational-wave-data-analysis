---
id: "STAT-TOURNAMENT-001"
title: "Robust estimation by pairwise density tournaments"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Trade metric entropy against pairwise separation to infer a model from contaminated observations without maximizing an unbounded likelihood."
aliases: ["Scheffé tournament", "robust minimum-distance estimator", "covering entropy"]
prerequisites: ["STAT-SCHEFFE-001"]
related_concepts: ["INFO-FANO-001", "STAT-CONTAMMOD-001"]
sources: ["PAPER-CHEN-GAO-2016"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Robust estimation by pairwise density tournaments

For a model family with a finite δ-net in total variation, compare every pair of candidate distributions using a bounded contrast on the set where their densities cross. Each candidate acquires wins and losses. A tournament estimator chooses a candidate with maximal wins under the source construction. Its risk depends on both the separation of models and the local or global complexity of the net. One can reason about failures by tracking which opponents could defeat a net point close to truth. [Chen, Gao & Ren, v2, §3 and Theorem 3.1](https://arxiv.org/abs/1511.04144v2)

For a transparent finite-family variant, record for each candidate the largest distance to an opponent beating it, zero if none. Return the candidate minimizing this radius. Suppose the true candidate j beats every rival more than δ away. Its loss radius is at most δ. Every candidate farther than δ loses to j and therefore has loss radius larger than δ. On this event the estimate lies within δ. If testing each far rival has mistake probability bounded by \(e^{-c n(\delta-2\epsilon)^2}\), a union bound over M rivals gives simultaneous failure probability at most \(M e^{-c n(\delta-2\epsilon)^2}\) under this exact-net experiment. The tests can reuse the same data because the union bound requires no independence between contests. With truth only approximated by a net point, the additional TV approximation error enters the allowable probability shift and hence the testing margin. A naive use of the exact-net guarantee omits this penalty.

In waveform inference the target metric might be source-frame strain or distance, while the tests use TV between observed detector laws. A large physical separation with a small TV gap is an identifiability failure, even if the numeric optimization is exact. A covering bound and an information-theoretic packing bound work in opposite directions and potentially certify a rate only when expressed in compatible metrics, including contamination floors. Enumerating all pairs costs quadratically in dictionary size before evaluating data. The argument is a feasibility or impossibility tool for large unmodelled waveform dictionaries; its reduction is specific to independent draws from a model distribution, rather than many pixels from one transient of fixed unknown shape.
