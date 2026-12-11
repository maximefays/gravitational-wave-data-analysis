---
id: INV-FACTORS-001
title: Can low-rank and sparse components be separated in a detector array?
domain: cross-disciplinary
status: source-reviewed
summary: Use support, factor ambiguities and tensor uniqueness conditions to assess
  which components of a time-frequency array can be assigned a physical origin.
aliases:
- matrix factorization
- low-rank models
- robust principal component analysis
- principal component pursuit
- tensor factorization
- CP decomposition
- Tucker decomposition
prerequisites:
- NET-RANK-001
related_concepts:
- INV-SPARSE-001
- NOISE-WIENER-001
- INV-STABLE-PCP-001
- INV-COSUPPORT-001
sources:
- PAPER-CANDES-RPCA-2011
- PAPER-KOLDA-BADER-2009
- PAPER-PARIKH-BOYD-2014
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Can low-rank and sparse components be separated in a detector array?

Form a real matrix \(M\) of common-unit features, documenting which axes are detectors, segments or frequencies. Principal component pursuit estimates \(L,S\) by minimizing \(\|L\|_*+\lambda\|S\|_1\) subject to \(M=L+S\). The nuclear norm sums singular values and the entry norm sums magnitudes. In the square, fully observed model the exact-recovery result uses a low-rank matrix whose singular vectors are spread across the coordinate basis, uniformly random corruption support of fixed cardinality, sufficiently small rank and corruption fraction, and \(\lambda=1/\sqrt{n}\). For rank \(r\) and compact SVD \(U\Sigma V^T\), the theorem bounds the largest row leverage of both factors by \(\mu r/n\) and also requires \(\max_{ij}|(UV^T)_{ij}|\le\sqrt{\mu r}/n\). Rank must be at most a constant times \(n/(\mu\log^2 n)\) and support size at most a sufficiently small constant times \(n^2\). Magnitudes of the corruptions can be large. Probability refers to support draws. Dense detector noise calls for a residual model or tolerance. [Candès et al., v1, §1.4, Theorem 1.1](https://arxiv.org/abs/0912.3599v1)

**Ambiguity in physical units.** A shared transient confined to a single time column can give \(M=u e_j^T\). Both \((M,0)\) and \((0,M)\) fit the same observations. Their costs are \(\|u\|_2\) and \(\lambda\|u\|_1\). Choosing a smaller penalty can switch the assignment without changing the model prediction. An astrophysical chirp can be sparse in one transform and spread out in another. Removing the low-rank or the sparse component therefore requires a physical check of signal retention. In a penalized solver, the proximal step for nuclear norm subtracts a threshold from each singular value down to zero, while the entrywise penalty shrinks individual entries. Thresholds have the units of the scaled optimization variables. [Parikh and Boyd, §§6.7 and 7.2](https://web.stanford.edu/~boyd/papers/pdf/prox_algs.pdf)

**Keeping the axes.** A rank-\(R\) matrix factorization \(UV^T\) has the same product after replacing factors by \(UQ,VQ^{-T}\) for any invertible \(Q\). A third data axis can restrict this freedom. A three-way CP model uses \(X_{ijk}=\sum_{r=1}^R a_{ir}b_{jr}c_{kr}\). If the Kruskal ranks (largest number of columns always linearly independent) sum to at least \(2R+2\), the exact factorization is essentially unique up to scaling and permutation. This is sufficient and concerns the exact algebraic model. Tucker instead uses a core and separate bases, with rotations absorbed by the core. Even when a CP fit is identifiable, high collinearity can make fitted factors unstable and certain best low-rank tensor approximations fail to exist. [Kolda and Bader, §§3.2–3.4 and 4, Eqs. (3.4), (4.1)](https://doi.org/10.1137/07070111X)

For detector × time × frequency data, a single delayed signal generally carries nonseparable phase and chirp evolution. Align the hypothesized delays and test separability of the remaining response before attaching a polarization or source label to any factor. Estimate rank and regularization on a declared ensemble. An alternating least-squares stationary point supplies neither a physical identification nor a false-alarm probability.

## When sparse disturbances align with the physical response

Let a detector-by-time matrix contain an additive term uvᵀ with u supported on one observatory and v supported on a short interval. This term has rank one and sparse entry support. Both a low-rank and a sparse component can explain it exactly. Allowing a bounded dense residual extends the feasible set to a ball. It cannot resolve the pre-existing nonunique decomposition: even at zero residual the perturbation can move between factors. Stable principal component pursuit supplies bounds under specific incoherence, random support and noise conditions. Detector coherence, off-source witnesses, or a separately justified structured-support model can help by restricting which decompositions are admissible. See INV-STABLE-PCP-001 for the dimension dependence and source conditions. This is an analytical extension of the identifiability argument.
