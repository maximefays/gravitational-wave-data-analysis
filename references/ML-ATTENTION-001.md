---
id: ML-ATTENTION-001
title: Position, symmetry and detector response in attention models
domain: machine-learning
status: analytically-checked
summary: Determine which waveform order an attention head can preserve and how a detector-response constraint affects reconstruction.
aliases:
- transformer
- attention mechanisms
- self-attention
- positional encoding
- permutation equivariance
- physics-informed learning
- coherent decoder
prerequisites:
- NET-PROJ-001
related_concepts:
- ML-SEGMENT-001
- ML-VIEWS-001
sources:
- PAPER-VASWANI-2017
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Position, symmetry and detector response in attention models

Let \(X\in\mathbb R^{n\times d}\) contain one embedding per time, patch or detector–time token. With \(Q=XW_Q, K=XW_K\in\mathbb R^{n\times d_k}\) and \(V=XW_V\in\mathbb R^{n\times d_v}\), a head returns \(A V\), where \(A=\operatorname{softmax}_{\rm row}(QK^T/\sqrt{d_k}+B)\). A finite pairwise bias \(B_{ij}\) can encode lag or position. A mask sets excluded logits to \(-\infty\), with at least one allowed key per row. The original scaling controls the variance of a sum of independent, unit-variance products. Trained features need not satisfy those assumptions. Multi-head attention concatenates outputs and mixes their feature dimensions. Residual and pointwise feed-forward layers allow changes beyond a convex average of the value vectors. Dense score construction costs \(O(n^2d_k)\) per head, with \(n^2\) pairwise weights in a materialized attention matrix. [Vaswani et al., Sec. 3.2, Eq. \(1\) and Table 1](https://arxiv.org/abs/1706.03762v7)

**Which symmetry survives.** Without \(B\), positions or asymmetric masks, permuting the tokens by \(P\) sends \(QK^T\) to \(P QK^T P^T\). Row softmax commutes with this simultaneous permutation. The output becomes \(PAV\), and sum pooling then makes it invariant. Two permutations of an identical set of local frequency tokens may describe an up-chirp and a down-chirp. Pooled position-free attention on those tokens has identical output by construction. A time coordinate, signed lag bias or ordered patch encoder can resolve the ambiguity. Absolute positions and padding can also introduce spurious associations between injections and window centers. Evaluate a translated injection and a translated background independently.

**Physics-informed constraints.** For a fixed sky direction and properly whitened detector vector \(d_f\), let \(F_f\) be the whitened complex response including antenna factors and propagation phases. A decoder \(\hat h_f\) constrained by \(\hat d_f=F_f\hat h_f\) can be trained or scored with a dimensionless term \(\sum_f\lVert d_f-F_f\hat h_f\rVert^2\) when coordinates have unit noise variance. In raw Fourier units use the inverse noise covariance and the transform's weights. In the unconstrained-amplitude known-sky limit minimizing this term yields the coherent projection. A learned prior or cross-frequency representation changes that estimator. At rank deficiency distinct polarizations can predict the same strain. A token mask that admits only travel times consistent with the detector baseline can retain a physically allowed delay while discarding unrelated pairs. Geometry, timing uncertainty and time resolution must justify each mask. This is a proposed transfer from the attention architecture. The original paper tested language, and the existing network projection entry provides the GW model. An attention weight is normalized within one query and lacks a noise reference for interpreting it as event significance. [Vaswani et al., Secs. 3.2–3.5](https://arxiv.org/abs/1706.03762v7) · [Coherent network model](https://doi.org/10.1103/PhysRevD.74.082005)
