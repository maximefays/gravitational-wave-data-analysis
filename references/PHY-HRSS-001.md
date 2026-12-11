---
id: "PHY-HRSS-001"
title: "Root-sum-square strain and polarization projection"
domain: "physics"
status: "analytically reviewed"
summary: "Convert between polarization norms, a detector's measured amplitude and the reported injection strength."
aliases: ["hrss", "burst amplitude", "polarization Gram matrix"]
prerequisites: ["DET-RESP-001"]
related_concepts: ["BURST-POWER-001", "PHY-FLUX-001"]
sources: ["PAPER-SUTTON-2013"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Root-sum-square strain and polarization projection

For square-integrable real tensor polarizations at Earth, set \(G_{AB}=\int h_A(t)h_B(t)dt\) in strain² s. The polarization root-sum-square amplitude is \(h_{\rm rss}=\sqrt{\mathrm{tr}\,G}\) in strain/√Hz. Parseval gives \(G_{AB}=2\operatorname{Re}\int_0^\infty \tilde h_A(f)\tilde h_B(f)^*df\) in the project convention. For finite real data the corresponding sum carries the physical bin width; DC and Nyquist have single rather than doubled weights. This quantity is unchanged by a rotation of the transverse polarization basis because the trace is invariant under orthogonal congruence. A source inclination changes the actual polarizations and can change the trace.

For one detector at fixed sky and long wavelengths, the projected squared norm is \(F G F^T\), where \(F=(F_+,F_\times)\). A delay changes neither norm for complete data. In flat one-sided noise \(S_n\), optimal squared SNR is \(2 F G F^T/S_n\). Thus a single reported polarization norm cannot determine detectability even for known stationary noise. For \(F=(1,0)\), a pure cross signal and a pure plus signal can have the same trace, yet one is invisible. Orthogonality of quadratures sets the real cross term to zero. Independence of stochastic polarizations does this in expectation and leaves realization-to-realization scatter. For colored noise use a frequency-weighted polarization Gram integral. A frequency-dependent detector response must remain inside that integral.

**Edition check.** The inspected v1 PDF prints an unsquared amplitude on the left of the squared-norm integral. Directly rescaling the strain by a positive constant doubles the amplitude for a factor of two and quadruples the integral. The squared definition also reproduces the energy scaling in Eq. (11). The inconsistency concerns the printed definition in this version. [Sutton, v1, pp. 2–4, Eqs. (3)–(4), (11), (18)](https://arxiv.org/pdf/1304.0210v1)

## Analysis workflows

- [Designing and reviewing an all-sky long-duration burst search](methodology/BURST-LONG.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Measuring transient-search recovery with injections](methodology/INJECTIONS-RECOVERY.md)
