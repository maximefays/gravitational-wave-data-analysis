# Inverse problems and optimization

Which components are measured, and which depend on a prior or structural penalty?

## [Block coherence of a projected signal dictionary](INV-BLOCK-COHERENCE-001.md)

Check whether competing waveform subspaces can be separated after applying the network response and whitening.

INV-BLOCK-COHERENCE-001 · block coherence, subcoherence, group sparse dictionary, joint polarization blocks

Prerequisites · [RMT-ANGLES-001](RMT-ANGLES-001.md), [INV-SPARSE-001](INV-SPARSE-001.md)

Evidence · source_checked, derivation_checked

## [Greedy selection of an entire waveform subspace](INV-BLOCK-PURSUIT-001.md)

Derive block correlation selection and distinguish exact noiseless recovery from sequential false alarms in noise.

INV-BLOCK-PURSUIT-001 · block orthogonal matching pursuit, BOMP, mixed l2,1 minimization, group selection

Prerequisites · [INV-BLOCK-COHERENCE-001](INV-BLOCK-COHERENCE-001.md)

Evidence · source_checked, derivation_checked

## [Block uncertainty between two waveform representations](INV-BLOCK-UNCERTAINTY-001.md)

Bound simultaneous group sparsity in two orthonormal bases to test whether shared morphology is physically discriminating.

INV-BLOCK-UNCERTAINTY-001 · block uncertainty relation, morphological component analysis, dual sparsity

Prerequisites · [INV-BLOCK-COHERENCE-001](INV-BLOCK-COHERENCE-001.md)

Evidence · source_checked, derivation_checked

## [What missing rows or disconnected observations imply for low-rank completion](INV-COMPLETE-001.md)

Check whether the acquisition mask permits identifying unobserved matrix entries before interpreting a completed detector record.

INV-COMPLETE-001 · matrix completion, mask graph, incoherence, missing detector rows

Prerequisites · [INV-FACTORS-001](INV-FACTORS-001.md)

Evidence · source_checked, derivation_checked

## [Uniqueness on a union of cosparse waveform spaces](INV-COSUPPORT-001.md)

Compare the measurement kernel with sums of candidate subspaces before claiming that sparse analysis coefficients identify a waveform.

INV-COSUPPORT-001 · analysis sparsity, cosupport, union of subspaces, secant injectivity

Prerequisites · [INV-SPARSE-001](INV-SPARSE-001.md)

Evidence · source_checked, derivation_checked

## [Can low-rank and sparse components be separated in a detector array?](INV-FACTORS-001.md)

Use support, factor ambiguities and tensor uniqueness conditions to assess which components of a time-frequency array can be assigned a physical origin.

INV-FACTORS-001 · matrix factorization, low-rank models, robust principal component analysis, principal component pursuit, tensor factorization, CP decomposition, Tucker decomposition

Prerequisites · [NET-RANK-001](NET-RANK-001.md)

Failure cases · [FAIL-INV-001](FAIL-INV-001.md)

Evidence · source_checked, derivation_checked

## [Gradient cosparsity, connected regions and invisible offsets](INV-GRADIENT-001.md)

Derive the dimension of a piecewise-constant image model from a graph of zero differences and check which offsets the network measures.

INV-GRADIENT-001 · graph total variation, fused lasso, gradient cosparsity, piecewise-constant fields

Prerequisites · [INV-COSUPPORT-001](INV-COSUPPORT-001.md)

Evidence · source_checked, derivation_checked

## [Dual certificates for exact nuclear-norm completion](INV-NUCLEAR-CERT-001.md)

Distinguish sufficient optimality conditions for recovering a particular low-rank matrix from assumptions on the random sampling ensemble.

INV-NUCLEAR-CERT-001 · nuclear norm completion, dual certificate, tangent space, subgradient

Prerequisites · [INV-COMPLETE-001](INV-COMPLETE-001.md)

Evidence · source_checked, derivation_checked

## [Which waveform components does a regularized network fit measure?](INV-REG-001.md)

Resolve regularized estimates into data-constrained and prior-constrained modes, and propagate each kind of uncertainty.

INV-REG-001 · linear inverse problem, nonlinear inverse problem, Tikhonov, Gaussian prior, variational regularization, resolution matrix, identifiability

Prerequisites · [NET-RECON-001](NET-RECON-001.md)

Failure cases · [FAIL-CLEAN-GUIDE-001](FAIL-CLEAN-GUIDE-001.md)

Evidence · source_checked, derivation_checked

## [When can sparse coefficients identify a coherent waveform?](INV-SPARSE-001.md)

Check identifiability of the projected dictionary, choose a noise radius or penalty, and separate waveform denoising from search significance.

INV-SPARSE-001 · sparse representations, compressed sensing, dictionary learning, basis pursuit denoising, LASSO, proximal gradient, soft thresholding, convex optimization

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-INV-001](FAIL-INV-001.md)

Evidence · source_checked, derivation_checked

## [Dense perturbations in principal component pursuit](INV-STABLE-PCP-001.md)

Separate assumptions on rank incoherence, sparse support and dense noise radius when applying a matrix decomposition to detector transients.

INV-STABLE-PCP-001 · stable principal component pursuit, noisy robust PCA, structured corruption, dense perturbations

Prerequisites · [INV-FACTORS-001](INV-FACTORS-001.md)

Evidence · source_checked, derivation_checked

## [Waveform constraints in a nearly aligned burst network](NET-CONSTRAINT-001.md)

Choose and calibrate a fixed-direction gain or an SNR-variability fit when both polarizations are mathematically observable but one is weak.

NET-CONSTRAINT-001 · dominant polarization frame, alignment factor, constraint likelihood, SNR variability, cWB regulator

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md), [NET-RANK-001](NET-RANK-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Polarization reconstruction and singular-value regularization](NET-RECON-001.md)

Quantify polarization noise amplification, regularization bias and the difference between a fitted response and a projector.

NET-RECON-001 · Moore-Penrose inverse, polarization degeneracy, Tikhonov, truncated SVD, three-detector burst inversion, timing mirror

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-RECON-001](FAIL-RECON-001.md), [FAIL-GRAM-ENDPOINT-001](FAIL-GRAM-ENDPOINT-001.md), [FAIL-EXTREME-001](FAIL-EXTREME-001.md), [FAIL-MIRROR-001](FAIL-MIRROR-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Predicting residual Newtonian noise from witness geometry](NOISE-WIENER-001.md)

Compute a witness array's residual target power from the witness and target cross spectra, sensor self-noise and the direction being measured.

NOISE-WIENER-001 · Wiener subtraction, seismic sensor array, Rayleigh waves, multiple coherence

Prerequisites · [DSP-PSD-001](DSP-PSD-001.md)

Failure cases · [FAIL-CAUSAL-WITNESS-001](FAIL-CAUSAL-WITNESS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested
