---
id: FAIL-SKETCH-PROBE-001
title: Testing an approximate range on the sketch that created it
summary: Training probes certify zero residual by construction for any matrix, including matrices with large unretained directions.
sources: [PAPER-HALKO-RANGE]
related_concepts: [RMT-PROBE-001, RMT-RANGE-001]
---

With \(Q=\mathrm{orth}(A\Omega)\), every fitting column obeys \((I-QQ^T)A\Omega=0\). For \(A=\operatorname{diag}(1,M)\) and a single fitting vector \(e_1\) the measured fitting residual is zero for every \(M\), while the operator residual equals \(M\) for \(M>0\). The zero-residual identity holds for any random fitting sketch as well.

Record which vectors generated the basis and how the basis was selected. A fresh independent Gaussian probe panel permits a conditional probabilistic certificate on the frozen matrix, at the cost of more matrix products. Treat any adaptive stopping over panels as a separate probability problem. Detector-noise and algorithmic randomness lead to different validation claims. [Halko, Martinsson and Tropp, §4.3](https://arxiv.org/abs/0909.4061v2)
