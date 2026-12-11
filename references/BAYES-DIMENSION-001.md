---
id: "BAYES-DIMENSION-001"
title: "Marginal evidence over atom count and exchangeable labels"
domain: "bayesian-inference"
status: "analytically reviewed"
summary: "A proper count prior, normalized conditional atom measure and disjoint dimension sum specify a trans-dimensional waveform model."
aliases: ["trans-dimensional evidence", "RJMCMC", "atom label permutations"]
prerequisites: ["BAYES-EVID-001"]
related_concepts: ["BAYES-ATOMVOLUME-001", "BAYES-SPECTRALLINES-001"]
sources: ["PAPER-LITTENBERG-BAYESLINE", "PAPER-LEE-NETWORK-2021"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Marginal evidence over atom count and exchangeable labels

For dimension k on a disjoint parameter space Θₖ, write Zₖ=∫L(d|θ,k)πₖ(θ)dθ and Z=ΣₖpₖZₖ. The posterior count probability is pₖZₖ/Z; the maximum-likelihood count and a plug-in posterior-mode count do not perform this sum. Include the empty model when its prior mass is positive. Normal priors on nuisance coordinates may integrate out unmeasured directions even when the local Fisher determinant vanishes. A configuration with many likelihood-equivalent labelings is one place where a single-mode Laplace estimate can seriously undercount a volume.

As an exact independent check, let two interchangeable atoms have iid continuous location priors g on a time interval. L depends only on their sum. The integral over both labeled times equals twice the integral over the ordered triangle with the same product density; ordering therefore requires the conditional density 2g(t₁)g(t₂) there. For k atoms the factor becomes k! if the iid configuration has no ties. Integrating a labeled model already counts all permutations. Adding a further k! afterward changes the physical count prior. Dependent spacing, amplitude ordering and atomic masses require their own normalization.

In a reversible birth move, suppose the map (θₖ,u)→θₖ₊₁ is bijective with Jacobian J, and use matched reverse death probabilities. The Metropolis ratio is the posterior density ratio times reverse/forward proposal probabilities (including choice of inserted/deleted coordinate), divided by the forward auxiliary density, times |J|. Distinct dimension proposals that leave the same model posterior invariant should give the same Z, though their mixing can differ. This is a fixed-prior argument for line counts, spline knots and signal atoms. A noise-line birth and a transient-wavelet birth have distinct physical likelihoods. Investigate prior sensitivity by changing the *declared* count law, then recalibrate the final search selection. [Littenberg & Cornish, §§III–IV](https://arxiv.org/abs/1410.3852) · [Lee et al., §III](https://arxiv.org/abs/2102.10816v1)
