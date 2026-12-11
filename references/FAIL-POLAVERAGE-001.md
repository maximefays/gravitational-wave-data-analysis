---
id: FAIL-POLAVERAGE-001
title: Inferring an unpolarized burst by averaging opposite helicities
summary: Positive and negative circular polarization can cancel in a band even with exact two-polarization reconstruction.
sources: [PAPER-LEE-STOKES-2025]
related_concepts: [NET-STOKESGRAM-001, NET-POLATOMS-001]
---

Suppose an ideal rank-two network recovers the Fourier polarization pairs (1,i) and (1,−i) in two equal-weight positive-frequency bins. Each is circular. In the source sign convention each has I=2 with V=+2 and −2 respectively. The band-integrated coherency is proportional to the identity, so its signed circular fraction, linear fraction and degree of polarization all vanish. The claim that the source emits no circular polarization fails even with exact reconstruction and a fixed basis. A global handedness convention merely reverses the two signs.

Record the band, weights, sign, whether absolute values enter before integration, the treatment of negligible total intensity, and whether posterior samples or summary waveforms are transformed. An intensity-weighted mean of |V|/I answers a question about local circularity, whereas ΣV/ΣI measures net handedness. A rank-deficient network introduces additional ambiguities before either calculation. [Lee et al., Eqs. (15)–(21)](https://arxiv.org/abs/2503.08050v1)
