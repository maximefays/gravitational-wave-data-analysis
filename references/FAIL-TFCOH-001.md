---
id: FAIL-TFCOH-001
title: Unit magnitude coherence from a single pair of complex coefficients
summary: The normalized outer product of one nonzero multichannel observation reports perfect pairwise magnitude coherence for every input.
sources: [PAPER-COVAS-2018]
related_concepts: [NET-TFCOH-001, TF-ATOMS-001]
---

At any pixel with \(xy\ne0\), \(|xy^*|^2/(|x|^2|y|^2)=1\). This holds for independent noise and for a coherent injection. A map that evaluates this ratio at each pixel and later averages the ratios has discarded the distinguishing phase information. Diagnose it by checking the order of the sums and the rank of the estimated local spectral matrix. Pool complex cross products over a declared ensemble before taking a magnitude, or use a phase-sensitive directed network statistic with a noise-based denominator. Pooling increases sample support while reducing time–frequency resolution. A long or poorly dephased averaging window can suppress a transient. Recalibrate for overlapping and selected cells. [Covas et al., §V.D](https://arxiv.org/abs/1801.07204v1)
