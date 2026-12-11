---
id: "PHY-TT-001"
title: "Transverse-traceless curvature and what strain measures"
domain: "physics"
status: "analytically reviewed"
summary: "Project a symmetric radiative tensor onto its two observable tensor polarizations and relate metric strain to geodesic deviation."
aliases: ["TT gauge", "linearized gravity", "geodesic deviation"]
prerequisites: ["DET-RESP-001"]
related_concepts: ["PHY-QUAD-001", "NET-RANK-001"]
sources: ["PAPER-SATHYAPRAKASH-SCHUTZ-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Transverse-traceless curvature and what strain measures

For a weak metric perturbation about flat space, an infinitesimal coordinate displacement adds a symmetrized gradient to the perturbation (its sign depends on the active/passive convention). The linearized curvature is invariant under that change. A vacuum plane tensor wave propagating along a unit vector \(k\) admits a transverse-traceless spatial representative. With \(P=I-kk^T\), define on symmetric matrices \(\Lambda(H)=PHP-\frac12P\operatorname{tr}(PH)\). Because \(P^2=P\) and \(\operatorname{tr}P=2\), the result is transverse, traceless and unchanged by a second application. A pure isotropic dilation \(H=aI\) has zero radiative projection. The transverse symmetric two-by-two block has three components; removing its trace leaves two. In the project's basis \(h_A=e_A^{ij}h^{TT}_{ij}/2\).

Locally freely falling test masses with short separation vector \(\xi\) have differential acceleration \(\ddot\xi^i=-c^2R^i{}_{0j0}\xi^j=\ddot h^{TT}_{ij}\xi^j/2\) in the usual curvature convention and \(x^0=ct\). Curvature has dimensions m⁻². For initially comoving masses in a wave that starts at zero, integrations give fractional length change \(u^Th^{TT}u/2\) along unit arm \(u\). This is a relative separation measurement. Assigning a physical displacement solely to the coordinate motion of one mirror would give gauge-dependent answers. TT coordinates can leave freely falling mirror coordinates fixed while their proper separation changes.

A polarization basis rotation by \(\psi\) rotates its component pair by twice the angle through the tensor products. Transform detector response inversely to preserve measured strain. The two states describe a GR far-zone vacuum wave. They do not prove that two interferometers can separately reconstruct both states, since that requires rank in the measured antenna matrix, nor do they constrain independent scalar or vector modes in an alternative model. Finite light travel time requires integrating along actual optical paths. [Sathyaprakash & Schutz, Secs. 2.2–2.4.1, Eqs. (1)–(8)](https://arxiv.org/abs/0903.0338)
