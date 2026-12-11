---
id: TF-FILTRATION-001
title: Connected-component persistence of a time-frequency image
domain: signal-processing
status: source-reviewed
summary: Measure prominence across levels while tracking how adjacency, boundary choices
  and phase removal constrain what the descriptor can distinguish.
aliases:
- persistent homology
- superlevel filtration
- elder rule
- component persistence
- merge tree
prerequisites:
- TF-ATOMS-001
related_concepts:
- TF-BOTTLENECK-001
- BURST-GRAPH-001
sources:
- PAPER-FASY-PERSISTENCE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Connected-component persistence of a time-frequency image

Freeze a finite pixel complex, its edge adjacency and a scalar field \(f\) such as energy after whitening. At level \(u\) include vertices with \(f\ge u\), edges when both endpoints have entered, and any prescribed higher-dimensional faces when all their boundaries have entered. As \(u\) falls this produces nested superlevel sets, equivalent to sublevel sets of \(-f\). For degree-zero persistence, a local maximum creates a component. When two components merge, the older component continues and the younger dies. Its lifetime equals peak height minus merge level, in the units of \(f\). Essential components surviving to the final complex require a stated convention. Use simultaneous levels or a tie rule for plateaus. [Fasy et al., §2](https://arxiv.org/abs/1303.7117v3)

On a three-vertex line with heights \(4,1,3\) there are two peaks above 1. At level 1 they merge, leaving one finite bar of length \(3-1=2\). Lowering the saddle increases persistence even if no signal peak grows. A diagonal chain of high pixels connects immediately with eight-neighbor image adjacency and can fragment with four-neighbor adjacency. Boundary wrapping across frequencies can add artificial loops. Choose the complex from resolution and physical semantics before comparing descriptors. A sum of energies along a long weak path can grow with its length while its topological persistence remains small if it lies on a similar-valued background.

A persistence diagram records levels and homological degrees, losing location, orientation and detector phases. Two translated isolated ridges can have the same diagram despite different agreement with sky-delay phases. One can retain representative supports for follow-up, although representatives can move substantially under a tiny perturbation when maxima are tied. A detector using bar lengths therefore needs both a physical interpretation for morphology and a calibration of its entire preprocessing and descriptor selection. Mathematical stability of feature levels has a separate role from sensitivity to low-amplitude GW tracks.

[Inspected source edition](https://arxiv.org/abs/1303.7117v3)
