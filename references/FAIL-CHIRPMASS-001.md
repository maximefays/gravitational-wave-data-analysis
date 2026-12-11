---
id: FAIL-CHIRPMASS-001
title: Reversing the source-to-detector mass transformation
summary: Interpreting observer-frame phasing as a source-frame mass assigns the wrong intrinsic scale and misconditions a population prior.
sources: [PAPER-SATHYAPRAKASH-SCHUTZ-2009]
related_concepts: [CBC-CHIRP-001, CBC-SIREN-001, BAYES-SELECT-001]
---

Fix source-frame chirp mass \(m\) and place the binary hypothetically at redshift two. Each wave cycle lasts three times as long in the observer frame, and the orbital solution's characteristic time is proportional to mass. The matching zero-redshift phasing corresponds to \(3m\). Replacing it by \(m/3\) gives an observer-frame mass ratio of nine between generated and modeled chirps. At a fixed observer frequency the leading chirp-rate ratio is \(9^{5/3}\). Amplitudes additionally depend on effective distance. The illustration in the opening paragraph of the inspected preprint's Sec. 8.3 uses the reciprocal relation relative to its own preceding mass-redshift prescription.

**Diagnostic.** Write both the source and observer clocks and propagate a dimensionless phase derivative. In a hierarchical population model also check the integration measure. At fixed redshift one mass coordinate obeys \(p(m_z|z)=p_s(m_z/(1+z)|z)/(1+z)\). Two dimensional mass coordinates evaluated jointly introduce the square of this inverse factor. The redshift prior and selection must be expressed in the same frame.

**Mitigation.** Attach a frame to each parameter and convert the likelihood coordinates and the population prior together. If redshift is uncertain, integrate it jointly with distances and other variables rather than converting with a single catalog point value. This requires an explicit cosmological or redshift model. [Sathyaprakash & Schutz, preprint p. 106](https://arxiv.org/abs/0903.0338)
