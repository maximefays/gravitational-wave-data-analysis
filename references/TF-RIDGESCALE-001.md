---
id: TF-RIDGESCALE-001
title: Selecting a transverse scale for a faint line
domain: signal-processing
status: source-reviewed
summary: Derive how smoothing changes ridge curvature, feature width and the resolution
  of adjacent tracks.
aliases:
- scale-normalized derivative
- ridge width
- line merger
- smoothing bandwidth
prerequisites:
- TF-HESSIAN-001
related_concepts:
- TF-FILTRATION-001
- TF-ATOMS-001
sources:
- PAPER-ANDERSON-RIDGES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Selecting a transverse scale for a faint line

Take a locally straight ridge with constant brightness along its tangent and Gaussian cross-section (I(x)=A e^{-x^2/(2w^2)}) in the normal coordinate (x). Smooth with a unit-area Gaussian of standard deviation (s) in that coordinate. Convolution conserves the transverse integral. Its width becomes (W=(w^2+s^2)^{1/2}), its peak becomes (Aw/W), and its central curvature has magnitude (Aw/W^3). A raw curvature threshold thus has scale-dependent physical units and always loses peak curvature as smoothing increases. Anderson and Balasubramanian analyze a smoothed TF image with derivative filters and discuss ridge fragmentation and short gaps in §III. Their empirical choice of resolution belongs to their image geometry. [Inspected manuscript, Eqs. (3.1)–(3.5)](https://arxiv.org/abs/gr-qc/9905023v2)

An independent scale diagnostic uses normalized curvature (s^2 |H''(0)|). Differentiating its log gives (2/s-3s/(w^2+s^2)=0), hence (s=√2 w) for the stated ideal Gaussian tube. This extremum assumes fixed peak amplitude of the original tube and a straight tangent over the filter footprint. A width inferred by scanning that response depends on the smoothing model and on conditioning on a detected maximum.

For two equal parallel ridges separated by distance (d), the smoothed midpoint is stationary by symmetry. Its curvature has the sign of (d^2/(4W^2)-1). For (d<2W) the two tracks merge into one midpoint maximum even in noiseless data. A wide kernel can bridge a gap while destroying evidence for separate components. In a TF plane a time-oriented and a frequency-oriented kernel have different projections on a given normal. When scales, angles, linking criteria or curvature thresholds are selected from data, freeze the full selection rule for background calibration. A visually smoother chirp can coincide with a weaker ability to distinguish crossings or source counts.

[Inspected source edition](https://arxiv.org/abs/gr-qc/9905023v2)
