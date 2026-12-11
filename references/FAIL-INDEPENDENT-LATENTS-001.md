---
id: FAIL-INDEPENDENT-LATENTS-001
title: Multiplying marginalized detector likelihoods redraws the waveform at each site
summary: Single-channel predictive distributions can all be correct while the network ranking loses its ability to distinguish common and differential modes.
sources: [PAPER-BERGER-LISEO-1999]
related_concepts: [BAYES-SHAREDLATENT-001, BAYES-INTNUIS-001, NET-PROJ-001]
---

At two equally sensitive sites with aligned responses, let a shared real Gaussian waveform amplitude be added to independent unit-normal noise at both sites. Records (a,a) and (a,−a) have identical individual squared amplitudes. A product of single-detector evidences obtained by independently marginalizing that amplitude assigns the same ranking to both records. In the actual shared model, only the sum coordinate has enlarged variance. Their shared-amplitude Bayes factors differ by a factor that grows exponentially with a² for fixed nonzero prior variance.

Inspect the conditional graphical model before manipulating the integrals. Holding a fixed waveform draw while generating all detector observations exposes the cross-channel covariance; drawing a fresh amplitude per detector destroys it. Retain the joint likelihood inside one integral over shared quantities and integrate truly site-specific nuisance terms separately with their conditional priors. An unrestricted jointly coherent instrumental process can still mimic the resulting signal likelihood. For nonlinear phases or sky geometry the joint integral may cost more than single-site fits. [Berger, Liseo & Wolpert, §2, elimination of random effects by integration](https://doi.org/10.1214/ss/1009211804)
