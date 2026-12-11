---
id: "CBC-SIREN-001"
title: "Standard sirens, detector-frame mass and inclination degeneracy"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Recover the distance scale of a compact binary and identify where waveform data leave source redshift and orientation confounded."
aliases: ["standard siren", "redshifted mass", "distance-inclination degeneracy"]
prerequisites: ["CBC-CHIRP-001", "DET-RESP-001"]
related_concepts: ["BAYES-SELECT-001", "NET-RANK-001"]
sources: ["PAPER-SATHYAPRAKASH-SCHUTZ-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Standard sirens, detector-frame mass and inclination degeneracy

Let \(f_o=f_s/(1+z)\) and \(dt_o=(1+z)dt_s\) for stable cosmological redshift. Then \(\dot f_o=\dot f_s/(1+z)^2\). Inserting \(f_s=(1+z)f_o\) in the circular chirp law gives \(\dot f_o\propto[(1+z)\mathcal M_s]^{5/3}f_o^{11/3}\); a vacuum waveform measures the detector-frame combination \(\mathcal M_z=(1+z)\mathcal M_s\). At leading order the tensor strain amplitude scale is \(A=4(G\mathcal M_z)^{5/3}(\pi f_o)^{2/3}/(c^4D_L)\), with \(h_+=A(1+u^2)\cos\phi/2\) and \(h_\times=A u\sin\phi\), \(u=\cos\iota\), up to a basis sign. Phasing fixes the mass combination entering the amplitude, so with antenna response and inclination known, amplitude determines luminosity distance. A population approaching face-on preferentially enters an amplitude-limited catalog.

A rank-one network generally measures one orientation-dependent complex amplitude. Varying distance and inclination together can preserve it. Even in a two-polarization network the ellipticity ratio \(2u/(1+u^2)\) has zero derivative at face-on, leaving poor local inclination precision. Higher modes, precession or independent inclination data can provide extra information. The vacuum redshift-mass symmetry persists unless source-frame information such as known feature scales, population priors, host redshift or a specified distance–redshift cosmology enters. Distance uncertainties also inherit instrument calibration and lensing effects.

**Edition-specific check.** The opening paragraph of Sec. 8.3 correctly prescribes multiplying source masses by \(1+z\), then illustrates \(z=2\) with a zero-redshift mass equal to one third of the original. For the same source-frame mass the equivalent zero-redshift phasing requires three times that mass. This is a discrepancy between that example and the preceding rule in the inspected preprint; the phase derivation specifies which mass is held fixed, and amplitude equivalence would require matching effective distance separately. [Sathyaprakash & Schutz, Secs. 3.4.2 and 8.3, preprint p. 106](https://arxiv.org/abs/0903.0338)
