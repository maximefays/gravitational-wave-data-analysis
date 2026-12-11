---
id: TF-CURVELET-001
title: Directional multiscale analysis of extended image structures
domain: cross-disciplinary
status: source-grounded
summary: Relate curvelet aspect ratio to local edge curvature and identify the assumptions needed to apply directional filtering to a strain spectrogram.
aliases: [curvelet transform, parabolic scaling, directional frame, extended structure detection, edge sparsity]
prerequisites: [TF-ATOMS-001]
related_concepts: [TF-RIDGE-001, BURST-GRAPH-001]
sources: [PAPER-CANDES-2006-CURVELETS]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Directional multiscale analysis of extended image structures

A curvelet analyzes a **two-dimensional image** \(I\) by inner products \(\langle I,\psi_{j\ell k}\rangle\) indexed by scale, orientation and position. At fine scales its short dimension is \(O(2^{-j})\) and its long dimension \(O(2^{-j/2})\). Its Fourier window selects an oriented wedge. Rotations, translations and scale-dependent angular sampling tile frequency space. A partition of unity in squared windows supplies a tight frame in the ideal construction. Summed coefficient magnitudes squared equal image energy, while redundant coefficients can be correlated. The digital wrapping transform windows the image FFT, wraps each wedge to a rectangular grid and applies local inverse FFTs. It costs \(O(n^2\log n)\) for an \(n\times n\) image. [Candès et al., §§2–4](https://doi.org/10.1137/05064182X)

**Why this shape?** Over a tangent segment of length \(L\) on a bounded-curvature edge, a second-order expansion gives normal departure \(O(\kappa L^2)\). Width of order \(L^2\) follows the edge at bounded curvature while picking up little off-edge area. For an otherwise smooth image with a \(C^2\) discontinuity curve of bounded curvature, the source cites the squared \(L^2\) approximation error bound \(O(m^{-2}(\log m)^3)\) from retaining the \(m\) largest curvelet terms. This is an approximation statement for a prescribed function class. A finite-width smooth chirp ridge, a junction of several tracks, a subtraction hole or a comb of spectral lines can have different coefficient decay. [Candès et al., §1.1 and Eqs. (2.4)–(2.8)](https://doi.org/10.1137/05064182X)

**Conditional transfer to a GW map.** Specify dimensionless image coordinates \(x=(t-t_0)/T_*\), \(y=(f-f_0)/F_*\) before interpreting angles or curvatures. The same chirp seen with a different axis ratio selects a different set of wedges. Define the image as power, centered power, or signed phase-corrected cross power, including masks and edge treatment. Linear curvelet coefficients of an already nonlinear power map generally have colored, non-Gaussian noise. For a fixed vectorized image with covariance \(C\), coefficient variance is \(\psi^H C\psi\) even if input pixels overlap. Thresholding absolute coefficients loses sign, and masks can create strong artificial edges. Compare reconstruction error on a declared image class separately from the recovered event fraction at a common search false-alarm rate. No GW reach or false-alarm law is supplied by the source.
