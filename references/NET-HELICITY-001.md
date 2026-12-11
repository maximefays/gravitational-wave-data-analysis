---
id: "NET-HELICITY-001"
title: "Circular-polarization localization and the face-on likelihood singularity"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Separate rank-one circular matched subspaces from a population-marginalized two-polarization binary likelihood."
aliases: ["helicity", "circular polarization", "face-on binary", "prior-volume effects"]
prerequisites: ["CBC-SIREN-001", "NET-MIRRORMATCH-001"]
related_concepts: ["NET-CONSTRAINT-001", "BAYES-EVID-001"]
sources: ["PAPER-FAIRHURST-2018"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Circular-polarization localization and the face-on likelihood singularity

For a restricted nonprecessing quadrupole waveform, \(u=\cos\iota\) gives amplitude factors \(a=(1+u^2)/2\) and \(b=u\) for two phase quadratures. Positive-frequency network amplitudes proportional to \(a F_+\pm i b F_\times\) can be written in the two circular response vectors \(c_\pm=F_+\pm i F_\times\). Their coefficients are \((a+b)/2=(1+u)^2/4\) and \((a-b)/2=(1-u)^2/4\), up to a phase and handedness convention. Face-on binaries occupy a single complex line. Near \(u=1\), the weak-helicity amplitude relative to the dominant one is \([(1-u)/(1+u)]^2\). Polarization rotation becomes degenerate with orbital phase in the strictly circular limit. Small departures can have weak observational effects even when total SNR is large.

For fixed sky, polarization hand, time and intrinsic shape, the rank-one fitted squared norm is \(|c_\pm^H z|^2/(c_\pm^H c_\pm)\) in whitened coordinates. Allowing both independent complex amplitudes increases fitted norm. A maximized likelihood consequently rewards extra freedom. Marginal likelihood instead integrates over a physical inclination prior, uniform \(u\) for isotropic orientations, and a distance prior with appropriate spatial and selection weights. Near exactly circular emission a quadratic Laplace approximation in four unconstrained amplitudes can become singular in physical coordinates. Integrate in nonsingular coordinates or handle asymptotic regions with their correct prior measure.

An edge-on binary, \(u=0\), has equal circular components that combine into linear polarization. A hard one-handed model can lose coherence and bias sky recovery even when the full two-polarization model fits. Network geometry can make the two circular vectors nearly parallel if one tensor polarization is poorly measured. Apparent evidence for a face-on distance then partly reflects the prior and the measurement rank. The source paper examines these effects for binary localization. A burst with unrelated frequency-dependent polarizations requires a different prior and template model. [Fairhurst, v1, Sec. 2 and Appendix A.2–A.3](https://arxiv.org/pdf/1712.04724v1)
