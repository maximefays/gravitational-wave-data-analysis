---
id: "PHY-FLUX-001"
title: "From strain to directional fluence and radiated burst energy"
domain: "physics"
status: "analytically reviewed"
summary: "Distinguish a measured line-of-sight fluence from total source energy and integrate broadband signals with their correct frequency moment."
aliases: ["energy flux", "isotropic-equivalent energy", "burst energetics"]
prerequisites: ["PHY-HRSS-001"]
related_concepts: ["BURST-EXPOSURE-001"]
sources: ["PAPER-SUTTON-2013"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# From strain to directional fluence and radiated burst energy

In the local wave zone of GR, cycle averaging a transverse-traceless metric wave gives energy flux \(c^3\langle \dot h_+^2+\dot h_\times^2\rangle/(16\pi G)\). The contraction over two tensor indices has already been performed. Integrating a complete differentiable burst in time removes dependence on a chosen average duration. With \(P_h(f)=|\tilde h_+|^2+|\tilde h_\times|^2\), the measured fluence is \(\mathcal F=\pi c^3(2G)^{-1}\int_0^\infty f^2P_h(f)df\). It has units J/m². A differentiating Fourier multiplier contributes \((2\pi f)^2\) and the two halves of the real spectrum contribute equally. At Euclidean distance \(r\), \(dE/d\Omega=r^2\mathcal F\). Integrating this angular distribution requires an emission model. The directly constructed isotropic-equivalent energy is \(E_{\rm iso}=4\pi r^2\mathcal F\).

Define \(f_{\rm rms}^2=\int f^2P_h df/\int P_h df\) on positive frequencies. Substitution of the Parseval norm gives the exact identity \(E_{\rm iso}=\pi^2 c^3 r^2 f_{\rm rms}^2 h_{\rm rss}^2/G\) under these propagation assumptions. Replacing the moment with the square of the frequency of maximum power adds a narrowband approximation. A component containing a fraction \(\epsilon\) of the norm at \(b f_0\) changes the normalized second moment from 1 to \(1+\epsilon(b^2-1)\). A weak high-frequency tail can therefore dominate the inferred energy.

The angular normalization can be derived independently. A linearly polarized axisymmetric oscillation has strain proportional to \(1-u^2\), \(u=\cos\iota\); averaging \((1-u^2)^2\) over uniform \(u\) gives \(8/15\) of its maximum. For quadrature rotating emission the relative power is \([((1+u^2)/2)^2+u^2]/2\), with average \(2/5\). Multiply the **optimally oriented** isotropic-equivalent energy by these factors. Applying them to an arbitrary observed inclination requires first undoing the inclination factor and its uncertainty. An observation at a radiation node cannot determine total energy. Cosmological bursts require observer and source frame frequencies, redshift and luminosity distance treated consistently. [Sutton, v1, Sec. 2, Eqs. (5)–(17)](https://arxiv.org/pdf/1304.0210v1)
