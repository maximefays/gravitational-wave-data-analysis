---
id: FAIL-NULLCOV-001
title: Inferring the full noise covariance from a clean null channel
summary: A signal-free triangular sum constrains only the action of the noise covariance on one vector.
sources: [PAPER-JANSSENS-2023-NULL]
related_concepts: [ET-NULLPSD-001, NET-NULL-001, SGWB-MARG-001]
---

Suppose the normalized common null direction is \(u=(1,1,1)^T/\sqrt3\). Model A has unit white instrument noise. Model B adds one independent narrow-band disturbance with pattern \(v=(1,-1,0)^T/\sqrt2\) and spectral power \(\lambda\). Both produce \(S_nu=u\) and a unit null spectrum for every nonnegative \(\lambda\), yet model B raises each of the first two site PSDs by \(\lambda/2\) and introduces a negative cross term. Longer integration of that null cannot discriminate between them. The same algebra applies if a field in the signal plane is renamed as a source component while its contribution is removed from instrumental noise, provided both covariances remain positive.

**Diagnostic.** Perturb the allowed noise model by a Hermitian matrix supported on the signal plane. Check whether each observable used to infer noise changes. Check whether assumed diagonal noise, known transfer signs, independent witnesses or externally constrained source spectra eliminate the ambiguity.

**Mitigation and cost.** Report the identifiable row sums and use explicit calibration or witness priors for additional components. Marginalizing the remaining uncertainty widens inferences on an astrophysical background. A null constructed with an approximate arm response also needs a leakage model. [Janssens et al., Sec. II.B](https://arxiv.org/pdf/2205.00416v3)
