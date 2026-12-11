---
id: ML-GROUP-CONV-001
title: Equivariant group correlation and detector symmetries
domain: machine-learning
status: source-reviewed
summary: Identify the group action on measurement channels and the exact operation
  that preserves it in a convolutional network.
aliases:
- group equivariant convolution
- group correlation
- intertwiner
- symmetry representation
prerequisites:
- ML-MESSAGE-001
related_concepts:
- ML-ORBIT-001
- NET-PROJ-001
sources:
- PAPER-COHEN-GROUP-CNN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Equivariant group correlation and detector symmetries

Let \(G\) be finite for concreteness. On scalar fields over \(G\), \(L_u f(h)=f(u^{-1}h)\). Define group correlation
\[
C_\psi f(g)=\sum_{h\in G} f(h)\,\psi(g^{-1}h)^* .
\]
Relabeling \(h=uk\) shows \(C_\psi(L_uf)(g)=C_\psi f(u^{-1}g)\), so the output transforms by the same left action. The index \(g\) includes orientation when rotations or reflections are part of the group. The result uses invariance of counting measure under relabeling; continuous analogues require Haar measure and integrability. Pointwise scalar nonlinearities commute with a permutation of argument indices. If channels themselves transform by nontrivial matrices, arbitrary pointwise channel operations need not intertwine those representations. [Cohen and Welling, §§3–4](https://arxiv.org/abs/1602.07576v3)

The action on the *complete* physical example matters. Relabeling detectors requires permuting antenna factors, positions, calibrations and cross-spectral covariance along with strain. Equal output for a relabeling with metadata held fixed would erase physical information. A change of polarization coordinates maps amplitudes and antenna factors inversely; network strain can remain fixed. A time-frequency image rotation, by contrast, interchanges axes in seconds and hertz and is seldom a physical GW symmetry. Specify whether the desired output shifts (arrival time), rotates in a parameter space (polarization), or remains invariant (event score).

Exact group convolution also assumes the discretization realizes a closed group action. Cropped time windows, gaps and resampling with interpolation can violate this. Verify closure of the finite action, boundary treatment and covariance transport before using the representation as an inductive bias. If only a subset of source populations obeys a symmetry, enforced weight sharing can average together distinct likelihood ratios. The group calculation proves equivariance of the layer, while statistical suitability requires checking the class distributions and scientific target separately.

[Inspected source edition](https://arxiv.org/abs/1602.07576v3)
