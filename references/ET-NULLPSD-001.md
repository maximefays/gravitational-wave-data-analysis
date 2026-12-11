---
id: "ET-NULLPSD-001"
title: "What a triangular null channel identifies about detector noise"
domain: "future-detectors"
status: "analytically reviewed"
summary: "Determine when null-channel cross spectra recover individual detector PSDs and exhibit a family of indistinguishable noise spectra."
aliases: ["Einstein Telescope", "triangular null stream", "PSD identifiability"]
prerequisites: ["NET-NULL-001", "DET-RESP-001"]
related_concepts: ["ET-SEISMIC-001", "SGWB-MARG-001"]
sources: ["PAPER-JANSSENS-2023-NULL"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# What a triangular null channel identifies about detector noise

For an equal-arm triangle in the colocated, long-wavelength approximation, the three Michelson tensors are pairwise arm differences so their cyclic sum vanishes. For calibrated strain channels ordered consistently this gives \(u^H F=0\), \(u=\mathbf1/\sqrt3\), for every sky direction. Superposing any number of waveforms leaves \(T=u^Hd=u^Hn\). Equal geometry creates this null even with unequal PSDs. Statistical independence of the null and a geometrically orthogonal signal channel requires additional covariance assumptions.

At one positive frequency use project CSD orientation \(S_n=E[nn^H]\) in common spectral units, taking signal and instrument noise independent. The vector of strain–null cross spectra is \(g=E[dT^*]=S_n u\) and the null PSD is \(u^Hg\). If noise is diagonal, \(S_{n,aa}=\sqrt3\, g_a\). In a two-sided Fourier convention both sides carry the same delta-function normalization. Correlated noise makes each cross spectrum a **row sum** and the null auto spectrum adds no independent equation. Let \(v=(1,-1,0)^T/\sqrt2\). For every \(\lambda\ge0\), \(S'_n=S_n+\lambda vv^H\) has the same \(g\) and null PSD, yet larger auto power in detectors 1 and 2. If a sky-independent signal covariance in the complementary subspace is also allowed, covariance can be reassigned between signal and noise subject to positivity. An assumption of known CSD ratios or a witness-transfer model can turn the problem into an identifiable lower-dimensional inversion. An arbitrary Hermitian \(3\times3\) spectrum cannot be learned from null cross spectra alone.

Relative calibration errors or unequal finite-arm propagation break the common tensor identity. For modeled response \(F+\delta F\), leakage power adds \(u^H\delta F S_h\delta F^H u\) to the null PSD for uncorrelated signal and noise. In that case even a loud true GW can yield an apparent noise feature. Construct the actual frequency-dependent response before interpreting a null excess. The article's later publisher correction concerns an affiliation. [Janssens et al., v3, Sec. II, Eqs. (7)–(10)](https://arxiv.org/pdf/2205.00416v3) · [Correction](https://doi.org/10.1140/epjp/s13360-023-04072-4)

## Analysis workflows

- [Review a third-generation detector sensitivity claim](methodology/3G-MOCK-CHALLENGE.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
