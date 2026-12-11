---
id: ML-MESSAGE-001
title: Message passing with directed detector geometry
domain: machine-learning
status: analytically-checked
summary: Determine which network observables a finite-depth graph model can use and
  how detector relabeling acts on phase constraints.
aliases:
- graph neural networks
- message passing
- instrument relabeling
- graph readout
prerequisites:
- NET-PROJ-001
related_concepts:
- NET-PROJ-001
- ML-SET-001
sources:
- PAPER-GILMER-MPNN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Message passing with directed detector geometry

At round t a directed edge j→i computes M_t(h_i,h_j,e_ij) from hidden node states and edge data. Node i sums incoming messages and updates its state with U_t. A graph output pools the final states using a symmetric readout. Shared edge and node functions make the update equivariant under a simultaneous permutation of nodes, adjacency, metadata and edge orientations. Inductively each state after t updates depends only on the radius-t neighborhood unless other global features were supplied. A readout can pool distant evidence, but a node estimating a local label cannot use an inaccessible remote phase. Deep graphs with identical initial labels and regular neighborhoods can retain identical node representations at every depth.

In a GW network a useful edge can carry an oriented delay or cross spectrum. In the project convention R_ij=x_i x_j* and R_ji=R_ij*. If the real and imaginary quadratures are edge features, exchanging receiver and sender changes the sign of the latter. For a known sky phase φ the projected contribution is Re[e^(-iφ)R_ij]. At φ=π/2 a purely imaginary positive correlation contributes positively while the conjugate contributes negatively. Encoding only the magnitude of the edge collapses those two observations. This can be correct for a phase-marginalized model and harmful for a phase-sensitive one. Edges sharing a detector also share noise samples; summing messages does not furnish independent trials.

Choose a graph whose vertices are detectors, time-frequency atoms or candidate events according to the requested inference. Check how a relabeling acts on the target: network-level event evidence is invariant; detector-specific reconstructed strain is equivariant. Locality by itself imposes neither a light-travel-time bound nor the tensor response model. Enforcing the geometric constraint in edge data gives a falsifiable assumption. Molecular-property prediction in the source is empirical evidence for a different scientific target.

**Evidence.** Manuscript §2, Eqs. (1)–(3), and its QM9 molecular readout. The delay-sign and locality checks are independent. [Inspected manuscript](https://arxiv.org/abs/1704.01212v2)
