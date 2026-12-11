---
id: BURST-HYSTERESIS-001
title: Seeded excursion components and minimum area
domain: burst-searches
status: source-reviewed
summary: Derive the seed survival of a low-threshold noise component and identify
  the morphological constraints of HACR.
aliases:
- HACR
- black and grey pixels
- two-threshold clustering
prerequisites:
- BURST-PERCOLATION-001
related_concepts:
- TF-FILTRATION-001
- BURST-CLUSTEREXCESS-001
sources:
- PAPER-GAIR-HACR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Seeded excursion components and minimum area

On one power map, choose lower and upper thresholds l≤u and an adjacency relation. Construct all connected components of {P>l}; retain a component if it contains a site with P>u and satisfies an area cut. Starting a flood fill at each bright seed gives the same distinct components when duplicates are merged. Gair and Jones use eight-neighbour connectivity and tune both thresholds together with a minimum pixel count. Specify whether the area cut is strict or inclusive, particularly at the singleton boundary. [§III.A](https://arxiv.org/abs/gr-qc/0610046v2)

For independent continuous identically distributed sites, condition on the complete lower-level binary pattern. At every occupied site the probability of exceeding u is r=Pr(P>u)/Pr(P>l); seed indicators are independent given those marks. A component of size S therefore survives the seed requirement with probability 1−(1−r)ˢ. If P is exponential with mean μ, r=exp[−(u−l)/μ]. The limit u=l retains every component. Taking u very large yields survival approximately Sr for fixed S. Multiplying the *appropriate adjacency's* size-specific component density by this factor and the area indicator gives the expected selected count. This independent derivation does not assume exponential marks for the general tail ratio and is not an event-level false-alarm probability.

A single point-like artifact can seed a weak connected filament; several bright patches connected by one thin bridge create one component. The component size counts resolved map pixels, so changing bin scale changes its physical interpretation. In contrast a graph path can be constrained to move forward in time, and two collinear dim patches separated by a gap can be on a path while occupying different components. A weak track below the upper threshold everywhere is lost regardless of its integrated energy. For overlapping rebinning or a structured glitch population, use a measured joint null for the full selection.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0610046v2)
