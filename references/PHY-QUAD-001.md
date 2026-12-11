---
id: "PHY-QUAD-001"
title: "Quadrupole radiation and the limits of source reconstruction"
domain: "physics"
status: "analytically reviewed"
summary: "Relate a retarded mass moment to radiative tensor strain and determine which source motions are invisible at leading order."
aliases: ["quadrupole formula", "mass multipoles", "transverse projection"]
prerequisites: ["PHY-TT-001"]
related_concepts: ["PHY-FLUX-001", "CBC-CHIRP-001"]
sources: ["PAPER-SATHYAPRAKASH-SCHUTZ-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Quadrupole radiation and the limits of source reconstruction

For a compact weak-field slow-motion source in its center-of-mass frame, define the trace-free mass quadrupole \(I_{ij}=\int\rho(x_i x_j-\delta_{ij}|x|^2/3)d^3x\). Its units are kg m². In an asymptotically flat wave zone at distance \(r\) large compared with the wavelength, the leading radiative term is \(h^{TT}_{ij}(t)=2G\Lambda_{ij,kl}\ddot I_{kl}(t-r/c)/(c^4 r)\). The source uses geometric units and begins with the full second mass moment. Applying the transverse-traceless projector annihilates its trace, giving this SI form and dimensionless strain. Conservation fixes the monopole to leading order, and the time derivative of the mass dipole is total momentum, constant for an isolated source. The quadrupole is therefore the first potentially time-dependent radiative mass moment.

For two point masses on a circular orbit of radius separation \(a\), \(I\) scales as \(\mu a^2\) for reduced mass \(\mu\). The products of rotating coordinates contain harmonics at twice orbital frequency. Differentiating twice therefore sets an amplitude scale \(G\mu a^2\Omega^2/(c^4 r)\) with angular factors and numerical coefficients fixed by orientation. Higher derivatives control power: the cycle-averaged quadrupole luminosity sums \(G\langle \dddot I_{ij}\dddot I_{ij}\rangle/(5c^5)\). This carries SI watts and agrees with integrating directional strain flux.

A spherically expanding shell can have considerable kinetic energy and a growing unprojected second moment, yet its trace-free moment vanishes. An axisymmetric change can also vanish along particular lines of sight. Even noiseless two-polarization strain at one viewing angle constrains only two components of a five-component trace-free moment's second derivative. Extra detectors around Earth primarily measure nearly the same viewing direction with different polarization responses. Recovering a unique internal mass motion requires extra physical assumptions. Near merger, relativistic corrections, higher modes and numerical waveforms are needed. [Sathyaprakash & Schutz, Secs. 2.4, 3.4](https://arxiv.org/abs/0903.0338)
