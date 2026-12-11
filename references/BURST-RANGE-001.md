---
id: "BURST-RANGE-001"
title: "Orientation moments and equivalent burst range"
domain: "burst-searches"
status: "analytically reviewed"
summary: "Convert a direction-dependent horizon into a rate-weighted volume under an explicit orientation, spatial and selection model."
aliases: ["horizon distance", "orientation-averaged range", "burst standard candle"]
prerequisites: ["PHY-FLUX-001"]
related_concepts: ["BURST-EXPOSURE-001", "PHY-HRSS-001"]
sources: ["PAPER-SUTTON-2013"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Orientation moments and equivalent burst range

Let a Euclidean standard candle of fixed spectrum give optimal SNR \(\rho(r,\xi)=B w(\xi)/r\), where \(\xi\) collects sky, inclination and polarization, \(0\le w\le1\), and \(B\) has units of length. Approximate selection by a deterministic cut on expected SNR at \(\rho_*\). At a given orientation the limiting radius is \(r_h w(\xi)\), with \(r_h=B/\rho_*\). A homogeneous density of sources contributes a radial measure \(r^2dr\), so averaging volume first gives \(R_{\rm eff}=r_h[E_\xi w^3]^{1/3}\). The orientation prior must match the population, including any external trigger selection. Taking the mean antenna factor, then cubing it, generally underestimates the volume by Jensen's inequality. For an idealized half-visible, half-blind population, the effective range is \(2^{-1/3}r_h\) while the mean limiting distance is \(r_h/2\).

For fixed narrowband energy and nearly constant PSD, the amplitude-distance relation implies \(B\propto [GE_{\rm GW}/(c^3 f_0^2 S_n(f_0))]^{1/2}\), with a factor set by the emission pattern and definition of optimal amplitude. Raising the frequency by two at fixed energy and PSD halves the range. Combining interferometers alters \(w\), through antenna patterns, sensitivity and any coincidence requirement. A scalar antenna average from one instrument cannot account for selection on multiple detectors.

For real pipelines replace the hard cut by \(\epsilon(r,\xi)\). The same volume construction becomes \(R_{\rm eff}^3=3\int_0^\infty r^2 E_\xi[\epsilon(r,\xi)]dr\) under the Euclidean model. Define selection for actual recovered astrophysical events, and specify finite injection support or a justified asymptotic continuation. A random background trigger in a coincidence window can otherwise mimic nonvanishing efficiency at infinite distance. The rule of thumb is a sensitivity forecast conditional on the specified cut. A measured FAR at a search threshold and a population efficiency are separate empirical inputs. [Sutton, v1, Secs. 3–5](https://arxiv.org/pdf/1304.0210v1)

## Analysis workflows

- [Designing and reviewing an all-sky long-duration burst search](methodology/BURST-LONG.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [From a recovered injection population to sensitive spacetime volume and rate](methodology/INJECTIONS-POPULATION.md)
- [Measuring transient-search recovery with injections](methodology/INJECTIONS-RECOVERY.md)
- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
