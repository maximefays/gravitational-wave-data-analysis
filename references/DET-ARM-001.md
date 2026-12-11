---
id: "DET-ARM-001"
title: "Finite light-travel-time antenna response"
domain: "detector-response"
status: "analytically reviewed"
summary: "Construct the direction-dependent complex response when a wave changes during the photon's round trip."
aliases: ["finite-arm transfer function", "long-wavelength approximation", "Michelson response"]
prerequisites: ["DET-RESP-001"]
related_concepts: ["NET-PROJ-001", "DET-CAVITY-001"]
sources: ["PAPER-RAKHMANOV-2008"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Finite light-travel-time antenna response

Take a fixed equal-arm Michelson in a plane tensor wave. A null ray traversing arm \(u\) accumulates a first-order travel-time perturbation \((2c)^{-1}\int u^i u^j h_{ij}(t_{\rm path},x_{\rm path})\,d\ell\) on each leg. Evaluating the perturbation on the unperturbed path is consistent at linear order. Use the source direction \(\Omega\) so the incident wave at \(x\) depends on \(t+\Omega\cdot x/c\). Let \(T_a=L/c\), \(T_\pm=T_a(1\pm u\cdot\Omega)\) and \(\operatorname{sinc}x=\sin x/x\). The outgoing and returning top-hat phase averages, referred to reception at the beam splitter, give
\[
D_u(f)=\tfrac12 e^{-2\pi i fT_a}\left[e^{i\pi fT_+}\operatorname{sinc}(\pi fT_-)+e^{-i\pi fT_-}\operatorname{sinc}(\pi fT_+)\right].
\]
The measured antenna coefficient is \(G_A=\frac12(D_u u^i u^j-D_v v^i v^j)e^A_{ij}\). Each arm factor is dimensionless. \(D_u(0)=1\) restores the point-detector tensor. For incidence perpendicular to the interferometer plane, both arms have \(D=e^{-2\pi ifT_a}\operatorname{sinc}(2\pi fT_a)\). This gives an exact response zero at the first free spectral range in that direction. Replacing the transfer by a direction-independent gain generally fails for oblique incidence. At arm-parallel incidence the apparent zero denominators in alternative formulas have finite sinc limits; the transverse polarization contraction vanishes along that arm.

For network analysis use each site's own two-arm tensor and site arrival phase once, then whiten with the full spectral covariance. A new basis changes the polarization columns coherently at every frequency. A scalar attenuation near a directional null is ill conditioned to interpret in relative-error units. Absolute response and its effect on the modeled likelihood remain well defined. This derivation applies to a single round trip; adding an optical cavity or calibrated readout requires the matching response convention. [Rakhmanov, Romano & Whelan, v1, Secs. 2–3, Eqs. (8)–(19)](https://arxiv.org/pdf/0808.3805v1)
