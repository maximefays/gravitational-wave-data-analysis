---
id: "NOISE-PSARRAY-001"
title: "Spatial covariance of longitudinal and transverse body-wave fields"
domain: "noise-subtraction"
status: "analytically reviewed"
summary: "Construct directional witness covariances from isotropic plane waves and use them to diagnose sensor-placement observability."
aliases: ["P-wave steering", "S-wave covariance", "seismic array design"]
prerequisites: ["NOISE-BODY-001", "NOISE-WIENER-001"]
related_concepts: ["NOISE-ARRAY-001", "ET-SEISMIC-001"]
sources: ["PAPER-BADARACCO-2019"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Spatial covariance of longitudinal and transverse body-wave fields

For homogeneous equal-direction-power plane waves in three dimensions, a P wave displaces along propagation \(n\), whereas S waves occupy the perpendicular plane. At one frequency let each Cartesian component have P-wave spectrum \(S_P\) and S-wave spectrum \(S_S\) at zero separation, assuming transverse polarization isotropy. For axes \(e_i,e_j\) at positions separated by \(d=r_i-r_j\), the signal CSD can be expressed through uniform angular expectation
\[
C_{ij}=3S_P E_n[(e_i^Tnn^T e_j)e^{ik_P n\cdot d}]
+\tfrac32 S_S E_n[e_i^T(I-nn^T)e_j\,e^{ik_S n\cdot d}].
\]
This is the integral form of the source's spherical-Bessel kernels. \(E[nn^T]=I/3\) fixes the factors, giving \((S_P+S_S)e_i^Te_j\) at zero separation. Antipodal symmetry makes the isotropic CSD real; directional excitation or phase-calibration errors can produce complex measurements. Sensor self-noise adds its own Hermitian matrix.

For a target acceleration use the P and S parts with weights \(2K,-K\) from the cavity coupling to form the witness–target cross vector. The residual fraction for optimal linear prediction is the Schur complement divided by target power. An array optimizing raw displacement reconstruction can therefore differ from one optimizing gravity subtraction: the component combination in the target can be nearly orthogonal to the displacement witnesses. Moving an instrument changes both its target cross term and its redundancy with other witnesses. The different wavenumbers in the two kernels and the dimensionless products \(k_P|d|,k_S|d|\) set the geometry, so a placement tuned at one frequency can perform poorly at another.

With equal noiseless colocated aligned sensors, repeating a position yields no new field direction. Independent sensor self-noise can be averaged away, but the field-mixture ambiguity persists even for infinitely many such channels. Frequency-band objectives (weighted mean, worst residual) and excavation limits imply different design questions. The source's optimized array geometries condition on its assumed field and a single centered test mass; field or multi-mass uncertainty must be independently assessed before transferring a residual target to ET. [Badaracco & Harms, v1, Secs. 2–4, Eqs. (2), (4)–(9)](https://arxiv.org/pdf/1903.07936v1)

## Analysis workflows

- [Design and evaluate a seismic witness array for Newtonian noise](methodology/NOISE-NEWTONIAN.md)
