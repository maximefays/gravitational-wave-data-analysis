---
id: FAIL-NET-RANK-001
title: A saturated response accepts any glitch
summary: A full row-rank two-site tensor response fits arbitrary site data exactly.
sources: [PAPER-CHATTERJI-2006]
related_concepts: [NET-RANK-001, NET-NULL-001, NET-PROJ-001]
---

A two-site search accepts a vanishing residual as evidence for consistency. With two free polarization amplitudes and invertible response, even a one-site impulse has zero residual. The failure occurs at fixed sky and persists in a sky search through invertible trial matrices. In the example \(F=((1,1),(1,-1)),\ d=(1,0)\), solve \(h=(1/2,1/2)\). The match is exact. A ratio with \(Q=0\) gives \(0/0\); treating it as zero silently admits all events.

Inspect \(D-r\), singular values and denominator before interpreting a null statistic. Confirm with the full-row-rank unit test in IMPL-NET-001. A third nonredundant measurement, a physically motivated polarization assumption, or across-bin constraints can make a new consistency question possible. The additional information and excluded signal population must be characterized separately. [Chatterji et al., II.B and II.D](https://arxiv.org/abs/gr-qc/0605002v2)
