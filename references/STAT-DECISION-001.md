---
id: "STAT-DECISION-001"
title: "Which likelihood test is optimal for a waveform family?"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Choose a rejection region by specifying the size constraint, alternative family, nuisance symmetry and loss."
aliases: ["Neyman–Pearson lemma", "UMP test", "monotone likelihood ratio", "composite hypotheses", "invariant test", "generalized likelihood-ratio test", "Bayesian hypothesis testing"]
prerequisites: ["STAT-MATCH-001"]
related_concepts: ["BAYES-EVID-001", "STAT-INFO-001", "STAT-MINIMAX-001", "STAT-KELLY-001"]
sources: ["PAPER-FAUSS-2021", "PAPER-ALLEN-2002"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Which likelihood test is optimal for a waveform family?

For a fixed experiment let \(\phi(x)\in[0,1]\) be its rejection probability. A level-\(\alpha\) test obeys \(\sup_{\theta\in\Theta_0}E_\theta\phi\le\alpha\). For two specified densities on the same measurement space use the dimensionless ratio \(L=p_1/p_0\). Select \(\phi_* =1\) above \(k\), zero below it, and randomize on the boundary if required for exact size. For every competing test, \((\phi_*-\phi)(p_1-kp_0)\ge0\) pointwise. Integration and the size constraint give \(E_1\phi_*\ge E_1\phi\). A set with positive alternative mass and zero null mass can always be accepted as signal at zero size cost. [Fauß et al., §IV, Eqs. (2)–(11)](https://arxiv.org/abs/2105.09836v1)

**A one-sided composite example.** Let \(y\in\mathbb R^D\) have unit noise covariance, mean \(a u\) for specified \(u\ne0\), and Gaussian noise. With \(Z=u^Ty/\|u\|\), every \(a>0\) yields an increasing likelihood ratio in \(Z\) against \(a=0\). The cut \(Z>\Phi^{-1}(1-\alpha)\) therefore simultaneously attains the best power at every positive amplitude. It also has level \(\alpha\) for the composite null \(a\le0\), since its power is increasing. This is the monotone-likelihood-ratio construction of a uniformly most powerful (UMP) test. Opposite signs of \(a\) require different optimal tails. For \(0<\alpha<1\) their continuous likelihood ratios give unique critical regions up to null sets, ruling out an unrestricted UMP test against both signs. With a sign-reflection invariance requirement, a test may use \(|Z|\). The symmetric mixture at fixed magnitude has ratio proportional to \(\cosh(|a|\|u\|Z)\), increasing in \(|Z|\). Among sign-invariant tests, upper \(|Z|\) cuts are uniformly optimal over magnitude. The choice of symmetry has a physical cost if polarity is known. [Karlin & Rubin](https://doi.org/10.1080/01621459.1956.10501355)

**Profiling or averaging unknown parameters.** A GLRT takes \(\sup_{\Theta_1}p(x|\theta)/\sup_{\Theta_0}p(x|\theta)\). For unrestricted real amplitude, twice its log is \(Z^2\). For nonnegative amplitude it is \(\max(0,Z)^2\), with null mass \(1/2\) at zero. At fixed shape the first has a one-degree chi-square null. Scanning a shape parameter identifiable only in the presence of signal changes that law. For Bayesian testing use the ratio of integrated densities under proper within-model priors. Given prior odds \(O_{10}\), losses \(c_{\rm FA},c_{\rm miss}>0\) and zero loss for correct decisions, reject when \(O_{10} B_{10}>c_{\rm FA}/c_{\rm miss}\). This follows by comparing the two conditional expected losses. A fixed prior mixture is itself a simple predictive alternative, so its LR also maximizes *prior-averaged* power at fixed size when the null predictive law is specified. Uniform power and uniform composite-null size require separate arguments.

All measurements here are in dimensionless whitened units after fixing the noise and response. Compute projections with the physical noise metric before applying these rules. The one-sided, symmetry-restricted and prior-mixture arguments above are project derivations. Allen et al. supply an explicit GW alternative for which a weak-signal score can be optimal only in a neighborhood of the null. [Allen et al., §II.A](https://arxiv.org/abs/gr-qc/0105100v2)
